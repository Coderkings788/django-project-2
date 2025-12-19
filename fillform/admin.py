from django.contrib import admin
from fillform.models import Registerform

class RegisterformAdmin(admin.ModelAdmin):
    list=('fname','lname','email')

admin.site.register(Registerform,RegisterformAdmin)
# Register your models here.
