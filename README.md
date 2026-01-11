# ALX Travel App - Celery Background Tasks

## Project Overview
This Django application implements background task management using Celery with Redis as the message broker. It handles asynchronous email notifications for booking confirmations.

## Features
- **Celery Integration**: Background task processing with Redis
- **Email Notifications**: Asynchronous booking confirmation emails
- **REST API**: BookingViewSet for creating bookings
- **Task Management**: Celery tasks for email sending

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Redis Server
```bash
redis-server
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Start Celery Worker
```bash
celery -A alx_travel_app worker --loglevel=info
```

### 5. Run Django Server
```bash
python manage.py runserver
```

## Testing
Create a booking via API and observe the email sent asynchronously in the console.

## Technologies
- Django 4.2+
- Celery 5.3+
- Redis
- Django REST Framework
