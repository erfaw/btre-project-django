from django.contrib import admin
from realtors.models import Realtor
from django import forms


class RealtorAdminForm(forms.ModelForm):
    class Meta:
        model = Realtor
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"* {field.label} "


class RealtorAdmin(admin.ModelAdmin):
    form = RealtorAdminForm
    list_display= ('id', 'name', 'email', 'hire_date', 'is_mvp')
    list_display_links= ('id', 'name',)
    list_filter= ('name',)
    list_per_page= 25

admin.site.register(Realtor, RealtorAdmin)
