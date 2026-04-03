from django.shortcuts import render, redirect
from django.contrib import messages

def contact(request):
    if request.method == 'POST': 
        user_id = request.POST['user_id']
        listing_id = request.POST['listing_id']
        listing_title = request.POST['listing_title']
        realtor_email = request.POST['realtor_email']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']
        messages.warning(request, 'Test Message')
        return redirect('listing', listing_id=listing_id ) 
