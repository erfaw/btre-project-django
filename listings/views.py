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
    # TODO: search and fetch data from db based on query params
    listings = Listing.objects.order_by('-list_date')
    context = {
        'price_choices': price_choices,
        'state_choices': state_choices,
        'bedroom_choices': bedroom_choices,
        'listings': listings,
    }
    return render(request, 'listings/search.html', context)