# Charging Station Management Application

A full-stack web application for managing electric vehicle charging stations with real-time updates, advanced filtering, and comprehensive admin controls.

## 🚀 Features

### Dashboard
- **Real-time Statistics**: Live count of stations, operational status, maintenance, and inactive stations (updates every 1 second)
- **Station Cards**: Visual display of all stations with status badges, images, and quick actions
- **Search Functionality**: Search stations by name or location
- **Status Filter**: Filter stations by operational status (Operational, Maintenance, Inactive)
- **Pagination**: Navigate through stations with intuitive pagination controls
- **Animations & Effects**: Smooth transitions, hover effects, and fade-in animations

### Station Management (Admin)
- **Create Stations**: Add new charging stations with all required information
- **Edit Stations**: Modify existing station details
- **Delete Stations**: Remove stations with confirmation dialog
- **View Details**: Click on stations to see full details

### Validation
- **Frontend Validation**:
  - Real-time input validation
  - Pin code must be 6 digits
  - URL format validation
  - Required field checking
  - Pattern validation for names and addresses

- **Backend Validation**:
  - Server-side form validation
  - Model-level validators
  - Database constraints
  - Comprehensive error messages

### UI/UX
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Conditional Styling**:
  - Green badge for Operational stations
  - Yellow badge for Maintenance stations
  - Red badge for Inactive stations
- **Auto-Refresh**: Statistics refresh every 1 second with animated counter updates
- **Animations**:
  - Card slide-up animation on load
  - Status badge pulse effect
  - Button hover and click animations
  - Alert slide-in animation
  - Loading spinner animation

### Data Structure
Each station includes:
- **Station Name**: Unique identifier with alphanumeric validation
- **Location Address**: Full address with validation
- **Pin Code**: 6-digit postal code
- **Connector Type**: CCS, Type 2, CHAdeMO, or AC Charger
- **Status**: Operational, Maintenance, or Inactive
- **Image**: Station photo/image
- **Location Link**: Google Maps link for directions

## 🛠️ Technology Stack

### Backend
- **Django 6.0.4**: Python web framework
- **SQLite**: Database
- **Pillow**: Image handling

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with animations
- **Vanilla JavaScript**: Minimal JS for interactivity
- **Font Awesome 6**: Icon library

## 📋 Requirements

- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd CSMA
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

```bash
# Apply migrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
# Follow prompts to create admin account
```

### 5. Create Media Directory

```bash
mkdir media
mkdir media/station_images
```

### 6. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000`

## 📱 Usage

### Dashboard Access
- Navigate to `http://localhost:8000/` to access the dashboard
- View all charging stations
- Use search and filters to find specific stations
- Watch real-time statistics update every second

### Adding a Station (Admin)
1. Click "Add Station" button
2. Fill in all required fields:
   - Station Name (minimum 3 characters)
   - Location Address
   - Pin Code (6 digits)
   - Connector Type
   - Status
   - Image upload
   - Location Link (valid Google Maps URL)
3. Submit the form
4. Station appears on dashboard immediately

### Editing a Station
1. Click "Edit" button on any station card
2. Modify the details
3. Submit to save changes
4. Dashboard updates in real-time

### Deleting a Station
1. Click "Delete" button on any station card
2. Confirm deletion in the confirmation dialog
3. Station is permanently removed

### Admin Panel
- Access Django admin at `http://localhost:8000/admin`
- Login with superuser credentials
- Manage stations directly from admin panel
- View creation and modification timestamps
- Advanced filtering and search

## 🧪 API Endpoints

### Dashboard
- `GET /` - Main dashboard with all stations

### Stations
- `GET /` - List all stations
- `GET /station/<id>/` - View station details
- `GET /create/` - Create station form
- `POST /create/` - Submit new station
- `GET /update/<id>/` - Edit station form
- `POST /update/<id>/` - Submit station update
- `GET /delete/<id>/` - Delete confirmation
- `POST /delete/<id>/` - Confirm deletion

### API Endpoints (AJAX)
- `GET /api/stats/` - Get real-time statistics (JSON)
- `GET /api/stations/` - Get stations with filters (JSON)

## 🎨 UI Features

### Status Badge Styling
- **Operational**: Green (#34a853) with checkmark icon
- **Maintenance**: Yellow (#fbbc04) with tools icon
- **Inactive**: Red (#ea4335) with X icon

### Animations
1. **Page Load**: Cards slide up with staggered animation
2. **Status Badge**: Continuous pulse effect
3. **Button Hover**: Translate down with shadow effect
4. **Alert Messages**: Slide in from top, auto-dismiss after 5 seconds
5. **Loading Spinner**: Continuous rotation
6. **Counter Updates**: Fade animation for stat changes

### Responsive Breakpoints
- **Desktop**: Full grid layout (up to 4 columns)
- **Tablet**: 2-column grid layout
- **Mobile**: Single column layout with full-width elements

## 🔒 Validation Rules

### Pin Code
- Must be exactly 6 digits
- Only numeric characters allowed
- Required field
- Example: `110001`

### Station Name
- Minimum 3 characters
- Alphanumeric with spaces, hyphens, dots, commas
- Required field
- Example: `Central Charging Hub`

### Location Link
- Must be valid URL format
- Preferably Google Maps link
- Required field
- Example: `https://maps.google.com/...`

### Address
- Text format with standard characters
- Minimum 5 characters
- Required field

## 📊 Real-time Updates

### Auto-Refresh Feature
- Statistics update every 1 second via AJAX
- Smooth counter animations
- No page reload required
- Background synchronization

### Live Statistics
- Total stations count
- Operational stations count
- Maintenance stations count
- Inactive stations count

## 🗄️ Database Schema

### Station Model
```
- id: Integer (Primary Key)
- name: CharField (100 chars)
- location_address: TextField
- pin_code: CharField (6 chars, validated)
- connector_type: CharField (choices)
- status: CharField (choices: operational, maintenance, inactive)
- image: ImageField (uploaded to media/station_images/)
- location_link: URLField (validated)
- created_at: DateTimeField (auto_now_add)
- updated_at: DateTimeField (auto_now)
```

## 🚀 Deployment

### Before Deploying

1. Set `DEBUG = False` in `settings.py`
2. Add your domain to `ALLOWED_HOSTS`
3. Set a secure `SECRET_KEY`
4. Configure proper database (PostgreSQL recommended)
5. Set up static file serving
6. Enable HTTPS

### Recommended Platforms
- Heroku
- PythonAnywhere
- DigitalOcean
- AWS Elastic Beanstalk

## 📝 Project Structure

```
CSMA/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
├── media/
│   └── station_images/
├── CSMA/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── stations/
    ├── migrations/
    │   └── __init__.py
    ├── templates/
    │   └── stations/
    │       ├── base.html
    │       ├── dashboard.html
    │       ├── form.html
    │       ├── confirm_delete.html
    │       └── detail.html
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## 🐛 Troubleshooting

### Issue: Images not displaying
- Ensure `media/` directory exists
- Check `MEDIA_URL` and `MEDIA_ROOT` in settings.py
- Verify image upload path

### Issue: Database errors
- Run `python manage.py migrate`
- Delete `db.sqlite3` and run migrations again
- Check Django version compatibility

### Issue: Static files not loading
- Run `python manage.py collectstatic`
- Check `STATIC_URL` configuration
- Verify file paths in templates

### Issue: Form validation errors
- Check field requirements
- Verify pin code format (6 digits)
- Ensure URL format is correct

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Created as a comprehensive demonstration of full-stack web development with Django.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues, questions, or suggestions, please create an issue in the repository.

## 🎯 Future Enhancements

- [ ] User authentication and permissions
- [ ] Availability calendar
- [ ] Booking system
- [ ] Payment integration
- [ ] Mobile app
- [ ] Real-time notifications
- [ ] Advanced analytics
- [ ] API rate limiting
- [ ] Caching system
- [ ] Email alerts

---

**Last Updated**: April 2026
**Version**: 1.0.0
