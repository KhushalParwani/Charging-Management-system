// API Base URL - Change this to your backend URL
const API_BASE_URL = 'http://localhost:8000';

// Fetch stations and display them
async function loadStations(page = 1) {
    try {
        const search = document.getElementById('search-input')?.value || '';
        const status = document.getElementById('status-filter')?.value || '';
        
        let url = `${API_BASE_URL}/api/stations/?page=${page}`;
        if (search) url += `&search=${search}`;
        if (status) url += `&status=${status}`;
        
        const response = await fetch(url);
        const data = await response.json();
        
        displayStations(data.stations);
        displayPagination(data.current_page, data.total_pages);
    } catch (error) {
        console.error('Error loading stations:', error);
        showMessage('Error loading stations', 'error');
    }
}

// Display stations as cards
function displayStations(stations) {
    const container = document.getElementById('stations-container');
    if (!container) return;
    
    if (stations.length === 0) {
        container.innerHTML = `
            <div class="empty-state" style="grid-column: 1 / -1;">
                <i class="fas fa-inbox"></i>
                <h3>No Stations Found</h3>
                <p>Create your first charging station to get started!</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = stations.map(station => `
        <div class="station-card">
            <div style="position: relative;">
                <img src="${station.image}" alt="${station.name}" class="card-image">
                <div class="card-status-badge status-${station.status_key}">
                    <i class="fas fa-circle"></i> ${station.status}
                </div>
            </div>
            
            <div class="card-content">
                <h3 class="card-title">${station.name}</h3>
                
                <div class="card-info">
                    <i class="fas fa-plug"></i>
                    <strong>${station.connector_type}</strong>
                </div>
                
                <div class="card-info">
                    <i class="fas fa-map-marker-alt"></i>
                    <span>${station.location_address}<br/>Pin: ${station.pin_code}</span>
                </div>
                
                <div class="card-actions">
                    <a href="${station.location_link}" target="_blank" class="btn btn-primary btn-sm">
                        <i class="fas fa-map"></i> Location
                    </a>
                    <button class="btn btn-success btn-sm" onclick="editStation(${station.id})">
                        <i class="fas fa-edit"></i> Edit
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteStation(${station.id})">
                        <i class="fas fa-trash"></i> Delete
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

// Display pagination
function displayPagination(currentPage, totalPages) {
    const container = document.getElementById('pagination-container');
    if (!container || totalPages <= 1) {
        container && (container.innerHTML = '');
        return;
    }
    
    let html = '';
    
    if (currentPage > 1) {
        html += `<a onclick="loadStations(1)"><i class="fas fa-chevron-left"></i> First</a>`;
        html += `<a onclick="loadStations(${currentPage - 1})"><i class="fas fa-chevron-left"></i> Previous</a>`;
    }
    
    for (let i = 1; i <= totalPages; i++) {
        if (Math.abs(i - currentPage) <= 2 || i === 1 || i === totalPages) {
            if (i === currentPage) {
                html += `<span class="current">${i}</span>`;
            } else {
                html += `<a onclick="loadStations(${i})">${i}</a>`;
            }
        }
    }
    
    if (currentPage < totalPages) {
        html += `<a onclick="loadStations(${currentPage + 1})">Next <i class="fas fa-chevron-right"></i></a>`;
        html += `<a onclick="loadStations(${totalPages})">Last <i class="fas fa-chevron-right"></i></a>`;
    }
    
    container.innerHTML = html;
}

// Refresh statistics
async function refreshStats() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/stats/`);
        const data = await response.json();
        
        document.getElementById('total-stations').textContent = data.total_stations;
        document.getElementById('operational-count').textContent = data.operational;
        document.getElementById('maintenance-count').textContent = data.maintenance;
        document.getElementById('inactive-count').textContent = data.inactive;
    } catch (error) {
        console.error('Error fetching stats:', error);
    }
}

// Apply filters
function applyFilters() {
    loadStations(1);
}

// Reset filters
function resetFilters() {
    const searchInput = document.getElementById('search-input');
    const statusFilter = document.getElementById('status-filter');
    if (searchInput) searchInput.value = '';
    if (statusFilter) statusFilter.value = '';
    loadStations(1);
}

// Handle form submission
async function handleFormSubmit(event, action = 'create') {
    event.preventDefault();
    
    const form = document.getElementById('station-form');
    if (!form) return;
    
    // Clear previous errors
    document.querySelectorAll('.form-error').forEach(el => {
        el.classList.remove('show');
        el.textContent = '';
    });
    
    // Validate
    const errors = validateForm();
    if (Object.keys(errors).length > 0) {
        displayFormErrors(errors);
        return;
    }
    
    const formData = new FormData(form);
    
    try {
        const url = `${API_BASE_URL}/${action}/`;
        const response = await fetch(url, {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': getCookie('csrftoken')
            }
        });
        
        if (response.ok) {
            showMessage('Station saved successfully!', 'success');
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1500);
        } else {
            const data = await response.json();
            displayFormErrors(data.errors || {});
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error saving station', 'error');
    }
}

// Validate form
function validateForm() {
    const errors = {};
    
    const name = document.getElementById('name')?.value.trim();
    if (!name || name.length < 3) {
        errors.name = 'Station name must be at least 3 characters';
    }
    
    const pinCode = document.getElementById('pin_code')?.value.trim();
    if (!pinCode || !/^\d{6}$/.test(pinCode)) {
        errors.pin_code = 'Pin code must be exactly 6 digits';
    }
    
    const locationLink = document.getElementById('location_link')?.value.trim();
    if (!locationLink) {
        errors.location_link = 'Location link is required';
    } else if (!locationLink.startsWith('http://') && !locationLink.startsWith('https://')) {
        errors.location_link = 'Location link must be a valid URL';
    }
    
    return errors;
}

// Display form errors
function displayFormErrors(errors) {
    Object.keys(errors).forEach(field => {
        const errorElement = document.getElementById(`${field}-error`);
        if (errorElement) {
            errorElement.textContent = errors[field];
            errorElement.classList.add('show');
        }
    });
}

// Preview image
function previewImage(input) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            const preview = document.getElementById('image-preview');
            preview.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
        };
        reader.readAsDataURL(input.files[0]);
    }
}

// Show message
function showMessage(text, type = 'success') {
    const container = document.getElementById('messages-container');
    if (!container) return;
    
    const alertClass = type === 'success' ? 'alert-success' : 'alert-error';
    const alertHTML = `
        <div class="alert ${alertClass}">
            <span>${text}</span>
            <button class="alert-close" onclick="this.parentElement.style.display='none';">&times;</button>
        </div>
    `;
    
    container.insertAdjacentHTML('beforeend', alertHTML);
    
    const alerts = container.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
}

// Edit station
function editStation(id) {
    window.location.href = `edit-station.html?id=${id}`;
}

// Delete station
async function deleteStation(id) {
    if (confirm('Are you sure you want to delete this station?')) {
        try {
            const response = await fetch(`${API_BASE_URL}/delete/${id}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken')
                }
            });
            
            if (response.ok) {
                showMessage('Station deleted successfully!', 'success');
                loadStations(1);
                refreshStats();
            }
        } catch (error) {
            console.error('Error:', error);
            showMessage('Error deleting station', 'error');
        }
    }
}

// Get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    loadStations(1);
    refreshStats();
    
    // Refresh stats every 1 second
    setInterval(refreshStats, 1000);
    
    // Search input enter key
    const searchInput = document.getElementById('search-input');
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                applyFilters();
            }
        });
    }
});
