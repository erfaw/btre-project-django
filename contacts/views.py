from django.shortcuts import render, redirect
from django.contrib import messages
from contacts.models import Contact

def contact(request):
    if request.method == 'POST': 
        user_id = request.POST['user_id']
        listing_id = request.POST['listing_id']
        listing_title = request.POST['listing_title']
        realtor_email = request.POST['realtor_email'] # suppose to send and email here for realtor
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']

        new_contact = Contact.objects.create(
            listing= listing_title,
            listing_id= listing_id,
            name= name,
            email= email,
            phone= phone,
            message= message,
            user_id= user_id,
        )
        new_contact.save()

        messages.success(request, 'Your request has been submitted, a realtor will get back to you soon')
        return redirect('listing', listing_id=listing_id ) 
