from django.contrib import admin
from services.models import  Service
# Register your models here.
class Serviceadmin (admin.ModelAdmin):
    list_display=('service_icon', 'service_title', 'service_des')
admin.site.register(Service,Serviceadmin)