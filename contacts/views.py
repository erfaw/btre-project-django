from django.shortcuts import render, redirect
from django.contrib import messages

def contact(request):
    if request.method == 'POST': 
        listing_id = request.POST['listing_id']
        messages.warning(request, 'Test Message')
        return redirect('listing', listing_id=listing_id ) 
