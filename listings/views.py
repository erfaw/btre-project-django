from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from listings.models import Listing
from listings.choices import price_choices, state_choices, bedroom_choices

def listings(request):
    listings = Listing.objects.order_by('-list_date').filter(is_published= True)
    paginator = Paginator(listings, 6)

    page = request.GET.get('page')
    page_listings = paginator.get_page(page)
    context = {
        'listings': page_listings,
    }
    return render(request, 'listings/listings.html', context)


def listing(request, listing_id):
    listing_to_show = get_object_or_404(Listing, pk= listing_id)
    context = {
        'listing': listing_to_show,
    }
    return render(request, 'listings/listing.html', context)


def search(request):
    listings = Listing.objects.order_by('-list_date')

    if 'keywords' in request.GET:
        keywords = request.GET['keywords']
        if keywords:
            listings = listings.filter(description__icontains= keywords)
    else: 
        keywords = None

    if 'city' in request.GET:
        city = request.GET['city']
        if city:
            listings = listings.filter(city__icontains= city)
    else: 
        city = None

    if 'state' in request.GET:
        state = request.GET['state']
        if state:
            listings = listings.filter(state__iexact= state)
    else: 
        state = None

    if 'bedrooms' in request.GET:
        bedrooms = request.GET['bedrooms']
        if bedrooms:
            listings = listings.filter(bedrooms__lte= bedrooms)
    else: 
        bedrooms = None

    if 'price' in request.GET:
        price = request.GET['price']
        if price:
            listings = listings.filter(price__lte= price)
    else: 
        price = None

    context = {
        'price_choices': price_choices,
        'state_choices': state_choices,
        'bedroom_choices': bedroom_choices,
        'listings': listings, # TODO : maybe there was a better way to send these fields
        'keywords': keywords,
        'city': city,
        'state': state,
    }
    return render(request, 'listings/search.html', context)