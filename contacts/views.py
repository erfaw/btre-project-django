from django.shortcuts import render, redirect
from django.contrib import messages
from contacts.models import Contact
from listings.models import Listing
# from django.core.mail import send_mail

def contact(request):
    if request.method == 'POST': 
        user_id = request.POST['user_id']
        if user_id == '0': 
            user_id = None
        listing_id = request.POST['listing_id']
        listing_title = request.POST['listing_title']
        realtor_email = request.POST['realtor_email'] # suppose to send and email here for realtor
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']

        if request.user.is_authenticated:
            has_contacted = Contact.objects.filter(listing_id= listing_id, user_id= user_id).exists()
            if has_contacted:
                messages.error(request, 'شما پیش از این برای این ملک درخواست ثبت کرده اید', 'danger')
                return redirect('listing', listing_id=listing_id )

        listing= Listing.objects.get(pk= listing_id)

        new_contact = Contact.objects.create(
            listing= listing,
            name= name,
            email= email,
            phone= phone,
            message= message,
            user_id= user_id,
        )
        new_contact.save()

        # send_mail(
        #     'Property Listing Inquiry',
        #     f'There has been an inquiry for {listing_title}. Sign into the admin panel for more info',
        #     'erfawn.h@gmail.com',
        #     [realtor_email, 'erfawn.h@gmail.com'],
        #     fail_silently= False
        # )

        messages.success(request, 'درخواست شما ثبت شد. مشاورانِ ما در اسرع وقت با شما تماس میگیرند')
        return redirect('listing', listing_id=listing_id ) 
