from django.db import models

class Poultry(models.Model):  # Renamed to Poultry
    """Model representing poultry with various attributes."""

    breed = models.CharField(max_length=100, help_text="Breed of the poultry.")
    white_eggs = models.IntegerField(null=True, blank=True, default=0, help_text="Number of white eggs produced.")
    brown_eggs = models.IntegerField(null=True, blank=True, default=0, help_text="Number of brown eggs produced.")
    cracked_eggs = models.IntegerField(null=True, blank=True, default=0, help_text="Number of cracked eggs produced.")
    feed = models.IntegerField(null=True, blank=True, default=0, help_text="Amount of feed consumed (in kg or appropriate unit).")
    quantity = models.IntegerField(default=1, help_text="Total number of birds.")
    image = models.ImageField(upload_to="poultry_images/", null=True, blank=True, help_text="Image of the poultry.")

    class Meta:
        ordering = ['breed']  # Orders by breed by default

    def __str__(self):
        return self.breed
