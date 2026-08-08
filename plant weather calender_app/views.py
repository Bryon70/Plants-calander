from django.db import models
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import PoultryForm, SignUpForm
import csv
from django.db.models import Sum, Count
from django.http import HttpResponse

class PoultryView(models.Model):
    breed = models.CharField(max_length=100)
    quantity = models.IntegerField(default=1)
    feed = models.IntegerField(null=True, blank=True, default=0)
    white_eggs = models.IntegerField(null=True, blank=True, default=0)
    brown_eggs = models.IntegerField(null=True, blank=True, default=0)
    cracked_eggs = models.IntegerField(null=True, blank=True, default=0)
   
   
    image = models.ImageField(upload_to="poultry_images/", null=True, blank=True)

    def __str__(self):
        return self.breed

def signup(request):
    """Handles user signup."""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

def signin(request):
    """Handles user sign-in."""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'registration/signin.html', {'error': 'Invalid username or password'})
    return render(request, 'registration/signin.html')

@login_required
def manage_account(request):
    """Allows users to change their password."""
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            return redirect('dashboard')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'registration/manage_account.html', {'form': form})

@login_required
def dashboard(request):
    """Displays user dashboard with poultry statistics."""
    total_poultry = PoultryView.objects.count()
    total_white_eggs = PoultryView.objects.aggregate(Sum("white_eggs"))["white_eggs__sum"] or 0
    total_brown_eggs = PoultryView.objects.aggregate(Sum("brown_eggs"))["brown_eggs__sum"] or 0
    total_cracked_eggs = PoultryView.objects.aggregate(Sum("cracked_eggs"))["cracked_eggs__sum"] or 0
    total_quantity = PoultryView.objects.aggregate(Sum("quantity"))["quantity__sum"] or 0
    total_feed = PoultryView.objects.aggregate(Sum("feed"))["feed__sum"] or 0

    poultry_by_breed = PoultryView.objects.values("breed").annotate(count=Count("id"))
    breed_labels = [entry["breed"] for entry in poultry_by_breed]
    breed_counts = [entry["count"] for entry in poultry_by_breed]

    context = {
        "total_poultry": total_poultry,
        "total_white_eggs": total_white_eggs,
        "total_brown_eggs": total_brown_eggs,
        "total_cracked_eggs": total_cracked_eggs,
        "total_quantity": total_quantity,
        "total_feed": total_feed,
        "breed_labels": breed_labels,
        "breed_counts": breed_counts,
    }
    return render(request, "poultry/dashboard.html", context)

@login_required
def poultry_list(request):
    """Displays a list of all poultry."""
    poultry = PoultryView.objects.all()
    return render(request, "poultry/poultry_list.html", {"poultry": poultry})

@login_required
def poultry_detail(request, pk):
    """Displays detailed information for a specific poultry item."""
    poultry = get_object_or_404(PoultryView, pk=pk)
    return render(request, "poultry/poultry_detail.html", {"poultry": poultry})

@login_required
def poultry_create(request):
    """Handles the creation of a new poultry item."""
    if request.method == "POST":
        form = PoultryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("poultry_list")
    else:
        form = PoultryForm()
    return render(request, "poultry/poultry_form.html", {"form": form})

@login_required
def poultry_update(request, pk):
    """Handles the update of an existing poultry item."""
    poultry = get_object_or_404(PoultryView, pk=pk)
    if request.method == "POST":
        form = PoultryForm(request.POST, request.FILES, instance=poultry)
        if form.is_valid():
            form.save()
            return redirect("poultry_list")
    else:
        form = PoultryForm(instance=poultry)
    return render(request, "poultry/poultry_form.html", {"form": form})

@login_required
def poultry_delete(request, pk):
    """Handles the deletion of a poultry item."""
    poultry = get_object_or_404(PoultryView, pk=pk)
    if request.method == "POST":
        poultry.delete()
        return redirect("poultry_list")
    return render(request, "poultry/poultry_confirm_delete.html", {"poultry": poultry})

@login_required
def export_poultry_csv(request):
    """Exports poultry data to a CSV file."""
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="poultry_data.csv"'
    writer = csv.writer(response)
    writer.writerow(["Breed", "White Eggs", "Brown Eggs", "Cracked Eggs", "Quantity", "Feed"])
    poultry = PoultryView.objects.all()
    for bird in poultry:
        writer.writerow([bird.breed, bird.white_eggs, bird.brown_eggs, bird.cracked_eggs, bird.quantity, bird.feed])
    return response

@login_required
def import_poultry_csv(request):
    """Imports poultry data from a CSV file."""
    if request.method == "POST" and request.FILES.get("csv_file"):
        csv_file = request.FILES["csv_file"]
        decoded_file = csv_file.read().decode("utf-8").splitlines()
        reader = csv.DictReader(decoded_file)

        for row in reader:
            PoultryView.objects.create(
                breed=row["Breed"],
                quantity=int(row["Quantity"]),
                white_eggs=int(row.get("White Eggs", 0)),
                brown_eggs=int(row.get("Brown Eggs", 0)),
                cracked_eggs=int(row.get("Cracked Eggs", 0)),
                
                feed=int(row.get("Feed", 0))
            )
        return redirect("poultry_list")
    return render(request, "poultry/import_poultry_csv.html")
