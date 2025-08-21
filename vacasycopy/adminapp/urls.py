from django.urls import path, include
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

   path('adminhomes', views.adminhomes, name='adminhomes'),
   path('categories', views.categories, name='categories'),
   path('deletecategory/<int:id>', views.deletecategory, name='deletecategory'),
   path('activity', views.activity, name='activity'),
   path('deleteactivity/<int:id>', views.deleteactivity, name='deleteactivity'),
   path('mngteacher', views.manageteacher, name='mngteacher'),
   path('approveteacher/<int:id>', views.approveteacher, name='approveteacher'),
   path('approvedteacher', views.approvedteacher, name='approvedteacher'),
   path('rejectteacher/<int:id>', views.rejectteacher, name='rejectteacher'),
   path('viewpayment/', views.viewpayments, name="viewpayments"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)