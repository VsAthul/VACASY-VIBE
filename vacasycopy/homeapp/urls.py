from django.urls import path, include
from .import views

urlpatterns = [
path('',views.index,name="index"),
path('aboutus/', views.about, name="about"),
path('contactus',views.contact, name="contact"),
path('teacherreg/',views.teacherreg,name="teacherreg"),

path('parentreg/',views.parentreg,name="parentreg"),
path('login/',views.logins,name="logins"),
 path('logout/', views.logout_view, name='logout'),
]