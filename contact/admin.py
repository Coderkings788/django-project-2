from django.contrib import admin
from contact.models import Service

class ServiceAdmin(admin.ModelAdmin):
    list=('fname','lname','email')
 
admin.site.register(Service,ServiceAdmin)
# Register your models here.
