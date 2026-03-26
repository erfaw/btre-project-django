from django.contrib import admin
from listings.models import Listing 

class ListingAdmin(admin.ModelAdmin):
    list_display= ('id', 'title', 'is_published', 'price', 'list_date', 'realtor')
    list_filter= ('realtor',)
    list_display_links= ('id', 'title', 'realtor',)
    list_editable= ('is_published',)

admin.site.register(Listing, ListingAdmin)
