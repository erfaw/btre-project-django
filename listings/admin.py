from django.contrib import admin
from listings.models import Listing 
from django import forms

class ListingAdminForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"* {field.label} "

class ListingAdmin(admin.ModelAdmin):
    form = ListingAdminForm
    list_display= ('id', 'title', 'is_published', 'price', 'list_date', 'realtor')
    list_filter= ('realtor',)
    list_display_links= ('id', 'title', 'realtor',)
    list_editable= ('is_published',)
    list_per_page= 25

admin.site.register(Listing, ListingAdmin)
