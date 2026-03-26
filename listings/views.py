from django.shortcuts import render
from listings.models import Listing

def listings(request):
    listings = Listing.objects.all()
    context = {
        'listings': listings,
    }
    return render(request, 'listings/listings.html', context)


def listing(request, listing_id):
    return render(request, 'listings/listing.html', {"listing_id": listing_id})


def search(request):
    return render(request, 'listings/search.html')