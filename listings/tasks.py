"""
Celery Tasks for Listings App
"""
from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_booking_confirmation_email(booking_id, user_email, listing_title, check_in, check_out, total_price):
    """
    Send booking confirmation email asynchronously
    """
    subject = f'Booking Confirmation - {listing_title}'
    
    message = f"""
    Thank you for your booking!
    
    Booking Details:
    - Property: {listing_title}
    - Check-in: {check_in}
    - Check-out: {check_out}
    - Total Price: ${total_price}
    
    Booking ID: {booking_id}
    
    We look forward to hosting you!
    
    Best regards,
    ALX Travel App Team
    """
    
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [user_email]
    
    send_mail(
        subject,
        message,
        from_email,
        recipient_list,
        fail_silently=False,
    )
    
    return f"Email sent to {user_email} for booking {booking_id}"
