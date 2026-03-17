from django.urls import path,include,re_path
from . import views
urlpatterns = [
    path('admin_login/',views.admin_login,name='admin_login'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('userinfo_show/',views.userinfo_show,name='userinfo_show'),
    path('edit/<int:pk>/',views.editform,name='editform'),
    path('delete/<int:d>/',views.delete,name='delete'),
    path('add/',views.add,name='add'),
    path("admin_logout/",views.admin_logout,name='admin_logout')
    
]
