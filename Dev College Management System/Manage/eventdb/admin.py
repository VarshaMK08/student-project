from django.contrib import admin
from .models import Events,EventHost,Registration,Hosts

# Register your models here.

admin.site.register(Events)
admin.site.register(EventHost)
admin.site.register(Hosts)
admin.site.register(Registration)
