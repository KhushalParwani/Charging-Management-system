from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q, Count
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
import json

from .models import Station
from .forms import StationForm


# Helper function to check if user is admin/staff
def is_admin(user):
    return user.is_staff or user.is_superuser


# Authentication Views
def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'stations/login.html')


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('dashboard')


# Dashboard view
def dashboard(request):
    """Display all stations with pagination, search, and filter"""
    stations = Station.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        stations = stations.filter(
            Q(name__icontains=search_query) | 
            Q(location_address__icontains=search_query)
        )
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        stations = stations.filter(status=status_filter)
    
    # Pagination
    paginator = Paginator(stations, 6)
    page = request.GET.get('page')
    try:
        stations_page = paginator.page(page)
    except PageNotAnInteger:
        stations_page = paginator.page(1)
    except EmptyPage:
        stations_page = paginator.page(paginator.num_pages)
    
    # Statistics
    stats = {
        'total_stations': Station.objects.count(),
        'operational': Station.objects.filter(status='operational').count(),
        'maintenance': Station.objects.filter(status='maintenance').count(),
        'inactive': Station.objects.filter(status='inactive').count(),
    }
    
    context = {
        'stations': stations_page,
        'search_query': search_query,
        'status_filter': status_filter,
        'stats': stats,
        'all_statuses': Station.STATUS_CHOICES,
    }
    return render(request, 'stations/dashboard.html', context)


# API endpoints for AJAX/auto-refresh

@require_http_methods(["GET"])
def api_stats(request):
    """Get real-time statistics"""
    stats = {
        'total_stations': Station.objects.count(),
        'operational': Station.objects.filter(status='operational').count(),
        'maintenance': Station.objects.filter(status='maintenance').count(),
        'inactive': Station.objects.filter(status='inactive').count(),
    }
    return JsonResponse(stats)


@require_http_methods(["GET"])
def api_stations(request):
    """Get stations with search, filter, and pagination"""
    stations = Station.objects.all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        stations = stations.filter(
            Q(name__icontains=search_query) | 
            Q(location_address__icontains=search_query)
        )
    
    # Filter
    status_filter = request.GET.get('status', '')
    if status_filter:
        stations = stations.filter(status=status_filter)
    
    # Pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(stations, 6)
    
    try:
        stations_page = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        stations_page = paginator.page(1)
    
    data = {
        'stations': [
            {
                'id': station.id,
                'name': station.name,
                'status': station.get_status_display(),
                'status_key': station.status,
                'connector_type': station.get_connector_type_display(),
                'image_url': station.image_url,
                'image_path': station.image_path,
                'image': station.image.url if station.image else '',
                'pin_code': station.pin_code,
            }
            for station in stations_page
        ],
        'total_pages': paginator.num_pages,
        'current_page': page,
        'total_count': paginator.count,
    }
    return JsonResponse(data)


# CRUD Operations

@login_required(login_url='login')
@user_passes_test(is_admin)
def create_station(request):
    """Create new station - Admin only"""
    if request.method == 'POST':
        form = StationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Station created successfully!')
            return redirect('dashboard')
        else:
            # Return form with errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StationForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'stations/form.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def update_station(request, pk):
    """Update existing station - Admin only"""
    station = get_object_or_404(Station, pk=pk)
    
    if request.method == 'POST':
        form = StationForm(request.POST, request.FILES, instance=station)
        if form.is_valid():
            form.save()
            messages.success(request, 'Station updated successfully!')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = StationForm(instance=station)
    
    context = {'form': form, 'action': 'Update', 'station': station}
    return render(request, 'stations/form.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def delete_station(request, pk):
    """Delete station - Admin only"""
    station = get_object_or_404(Station, pk=pk)
    
    if request.method == 'POST':
        station.delete()
        messages.success(request, 'Station deleted successfully!')
        return redirect('dashboard')
    
    context = {'station': station}
    return render(request, 'stations/confirm_delete.html', context)


def station_detail(request, pk):
    """View station details"""
    station = get_object_or_404(Station, pk=pk)
    context = {'station': station}
    return render(request, 'stations/detail.html', context)
