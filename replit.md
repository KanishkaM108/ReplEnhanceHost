# Careers & Keys - Django Web Application

A modern Django web application for job placement services and property listings, hosted on Replit with responsive design and production-ready configuration.

## Overview

Careers & Keys is a dual-purpose platform that helps users:
1. **Find Dream Jobs**: Register for job placement services with interview preparation and referrals
2. **Find Dream Homes**: Browse verified property listings with flexible EMI options

## Features

### Job Services
- Candidate registration with detailed profile management
- Interview preparation and career guidance
- Direct job referrals to partner companies
- Professional admin dashboard for applicant management

### Property Services
- Property listings with detailed specifications
- Verified properties with transparent pricing
- Property detail pages with image galleries
- Search and filter functionality

### Design & UX
- Modern, responsive design using custom CSS
- Mobile-first approach with hamburger menu
- Professional color scheme with gradient accents
- Font Awesome icons and Google Fonts (Inter, Poppins)
- Smooth animations and hover effects
- Accessible and user-friendly interface

## Technology Stack

### Backend
- Django 5.2.7
- Python 3.11
- SQLite database
- Gunicorn WSGI server
- Whitenoise for static file serving

### Frontend
- Custom CSS with responsive design
- Font Awesome 6.4.0 icons
- Google Fonts (Inter, Poppins)
- Vanilla JavaScript for interactions

## Project Structure

```
careersandkeys/
├── manage.py
├── requirements.txt
├── .gitignore
├── replit.md (this file)
├── careersandkeys/
│   ├── settings.py          # Django settings
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
└── main/
    ├── models.py            # Applicant & Property models
    ├── views.py             # View functions
    ├── forms.py             # Form classes
    ├── admin.py             # Admin configuration
    ├── urls.py              # App URL patterns
    ├── templates/           # HTML templates
    │   ├── base.html
    │   ├── home.html
    │   ├── jobs_register.html
    │   ├── jobs_success.html
    │   ├── properties.html
    │   ├── property_detail.html
    │   └── admin_applicants.html
    └── static/
        └── css/
            └── style.css    # Main stylesheet
```

## Environment Variables

### Required for Production

| Variable | Description | Example |
|----------|-------------|---------|
| `SESSION_SECRET` or `SECRET_KEY` | Django secret key for cryptographic signing | Auto-set by Replit |
| `DEBUG` | Enable/disable debug mode (default: False) | `False` |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hosts | `example.com,www.example.com` |

### Optional

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection URL | SQLite (db.sqlite3) |

**Note**: Replit automatically provides `SESSION_SECRET` environment variable, which is used for Django's `SECRET_KEY`.

## Database Models

### Applicant Model
- Full name, email, phone
- Experience years, skills, preferred role
- Location, expected CTC
- Resume URL
- Registration fee and payment status

### Property Model
- Title, city, price
- Bedrooms, bathrooms, area (sqft)
- Image filename, description
- Creation timestamp

## Admin Access

**Admin Panel**: `/admin/`
- Username: `admin`
- Password: `admin123`

**Applicants Dashboard**: `/dashboard/applicants/`
- Requires staff permissions
- View all applicants with filtering

## Security Configuration

### Production Security Features
- SECRET_KEY required from environment (no hardcoded fallbacks)
- DEBUG defaults to False for production
- Secure cookies in production (CSRF_COOKIE_SECURE, SESSION_COOKIE_SECURE)
- X-FRAME-OPTIONS set to SAMEORIGIN
- ALLOWED_HOSTS configurable via environment
- Whitenoise for secure static file serving
- CSRF protection enabled
- Password validation enforced

### Development Mode
- Development secret key for local commands only (migrate, runserver, shell)
- Less restrictive cookie settings for local development
- Detailed error pages when DEBUG=True

## Deployment on Replit

### Current Configuration
The project is configured to run on Replit with:
- Gunicorn server on port 5000
- Static files served via Whitenoise
- SQLite database (auto-created)
- Production-ready security settings

### Workflow
The Django server runs via:
```bash
gunicorn --bind 0.0.0.0:5000 --reuse-port careersandkeys.wsgi:application
```

### First-Time Setup
If starting fresh, run:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## Sample Data

The project includes 3 sample properties:
1. **Modern 3BHK Apartment in Downtown** - Mumbai (₹85 Lakhs)
2. **Spacious 2BHK with Garden View** - Bangalore (₹62 Lakhs)
3. **Luxury 4BHK Penthouse** - Delhi (₹1.5 Crores)

## Development

### Local Commands
```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Collect static files
python manage.py collectstatic

# Open Django shell
python manage.py shell
```

### Adding Properties
Use the Django admin panel at `/admin/` to add new properties with:
- Title and description
- Location (city)
- Price in INR
- Specifications (bedrooms, bathrooms, area)
- Optional image filename

### Form Customization
Forms are customized in `main/forms.py` with Bootstrap-compatible CSS classes and placeholders for better UX.

## Recent Changes

### Latest Updates (November 2025)
- Enhanced frontend design with modern, responsive CSS
- Improved security configuration (production-ready settings)
- Added comprehensive form styling and validation
- Implemented mobile-responsive navigation
- Created professional admin dashboard
- Added sample property data
- Configured Replit hosting with Gunicorn and Whitenoise

## User Preferences

- **Coding Style**: Clean, readable code following Django best practices
- **Design Philosophy**: Modern, professional UI with excellent UX
- **Security First**: Production-ready configuration with no hardcoded secrets
- **Deployment**: Optimized for Replit hosting platform

## Next Steps / Future Enhancements

1. **Payment Integration**: Add Razorpay/Stripe for registration fee collection
2. **Image Uploads**: Implement property image upload with cloud storage
3. **Email Notifications**: Send confirmation emails for registrations
4. **Advanced Filtering**: Add price range, location-based property search
5. **User Accounts**: Allow users to track application status
6. **Property Inquiry**: Add contact form for property inquiries
7. **Maps Integration**: Display property locations on maps
8. **Analytics Dashboard**: Track registrations and property views

## Support & Contact

For issues or questions about this application:
- Check Django documentation: https://docs.djangoproject.com/
- Review Replit docs: https://docs.replit.com/
- Contact: admin@careersandkeys.com (update with actual email)

---

© 2025 Careers & Keys. Built with Django on Replit.
