from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from poultry_app import views  # Adjust the import according to your app's structure

urlpatterns = [
    path('', views.dashboard, name='home'), 
    path('admin/', admin.site.urls),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),  # Ensure this matches the view name
    path('manage_account/', views.manage_account, name='manage_account'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('poultry/', views.poultry_list, name='poultry_list'),
    path('poultry/<int:pk>/', views.poultry_detail, name='poultry_detail'),
    path('poultry/create/', views.poultry_create, name='poultry_create'),
    path('poultry/<int:pk>/update/', views.poultry_update, name='poultry_update'),
    path('poultry/<int:pk>/delete/', views.poultry_delete, name='poultry_delete'),
    path('export/csv/', views.export_poultry_csv, name='export_poultry_csv'),
    path('import/csv/', views.import_poultry_csv, name='import_poultry_csv'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
