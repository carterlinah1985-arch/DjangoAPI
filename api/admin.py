from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display=("name", "roll","city")

admin.site.register(Student, StudentAdmin)    
