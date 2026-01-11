"""
Views for Listings App
"""
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Listing, Booking
from .tasks import send_booking_confirmation_email


class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Booking CRUD operations
    """
    queryset = Booking.objects.all()
    
    def create(self, request, *args, **kwargs):
        """
        Create booking and trigger email task asynchronously
        """
        # Extract data from request
        listing_id = request.data.get('listing_id')
        user_email = request.data.get('user_email')
        check_in = request.data.get('check_in')
        check_out = request.data.get('check_out')
        total_price = request.data.get('total_price')
        
        try:
            listing = Listing.objects.get(id=listing_id)
        except Listing.DoesNotExist:
            return Response(
                {'error': 'Listing not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Create booking
        booking = Booking.objects.create(
            listing=listing,
            user_email=user_email,
            check_in=check_in,
            check_out=check_out,
            total_price=total_price
        )
        
        # Trigger email task asynchronously using delay()
        send_booking_confirmation_email.delay(
            booking_id=booking.id,
            user_email=user_email,
            listing_title=listing.title,
            check_in=str(check_in),
            check_out=str(check_out),
            total_price=str(total_price)
        )
        
        return Response(
            {
                'message': 'Booking created successfully',
                'booking_id': booking.id,
                'email_status': 'Email will be sent shortly'
            },
            status=status.HTTP_201_CREATED
        )
