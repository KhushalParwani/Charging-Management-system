from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main views
    path('', views.dashboard, name='dashboard'),
    path('station/<int:pk>/', views.station_detail, name='station_detail'),
    
    # CRUD operations
    path('create/', views.create_station, name='create_station'),
    path('update/<int:pk>/', views.update_station, name='update_station'),
    path('delete/<int:pk>/', views.delete_station, name='delete_station'),
    
    # API endpoints
    path('api/stats/', views.api_stats, name='api_stats'),
    path('api/stations/', views.api_stations, name='api_stations'),
]

