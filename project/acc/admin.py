from django.contrib import admin
from  .models import userinfo
from django.urls import path
from django.contrib.auth.hashers import make_password
from django.template.response import TemplateResponse


class infoAdmin(admin.ModelAdmin):
        list_display=["username",'email',]
        search_fields=['username']
        list_per_page=10
        ordering=["username"]
        list_filter=['username','email']

        def save_model(self, request, obj, form, change):
                if not obj.password.startswith('pbkdf2_'):
                     obj.password = make_password(obj.password)
                super().save_model(request, obj, form, change)    

       
admin.site.register(userinfo,infoAdmin)
admin.site.site_header='my project '
admin.site.site_title='admin site'
admin.site.index_title='welcome admin page'
