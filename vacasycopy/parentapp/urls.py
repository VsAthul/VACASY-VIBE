from django.urls import path, include
from .import views

urlpatterns = [

   
   path('add_child/',views.add_child, name='add_child'),
    path('parenthome/',views.parenthome, name='parenthome'),
    path('loadcourses/',views.loadcourses, name='loadcourses'),
    path('teachers/category/<int:category_id>/',views.teachers_by_category, name='teachers_by_category'),
    path('teachers/nearest/',views.nearest_teachers, name='nearest_teachers'),
    path('join_course/<int:teacher_id>/',views.join_course, name='join_course'),
    path('batch/schedule/<int:batch_id>/',views.batch_schedule, name='batch_schedule'),
    path('join-batch/',views.join_batch, name='join_batch'),
    path('delete-child/<int:child_id>/',views.delete_child, name='delete_child'),
     path('children/', views.view_children, name='view_children'),
    path('child/<int:child_id>/batches/', views.get_child_batches, name='get_child_batches'),
    path('batch/<int:batch_id>/schedule/', views.get_batch_schedule, name='get_batch_schedule'),
   

     path("parent/student-progress/", views.parent_studentprogress, name="parent_studentprogress"),
    path("get-batches/<int:child_id>/", views.get_batches, name="get_batches"),
    path("get-progress/<int:child_id>/<int:batch_id>/", views.get_progress, name="get_progress"),
     path('payment/', views.payment_view, name='payment'),
      path('get_payment_details/<int:batch_id>/<int:child_id>/', views.get_payment_details, name='get_payment_details'),
       path('save_payment/', views.save_payment, name='save_payment'),
        path('child_profiles/', views.child_profiles, name='child_profiles'),
         path('update_parent_profile/',views.update_parent_profile, name='update_parent_profile'),
        path('get-batch-schedule/',views.get_batch_schedules, name='get_batch_schedule'),
          path('teachers/', views.teacher_list, name='teacher_list'),
    path('submit-review/<int:teacher_id>/', views.submit_review, name='submit_review'),
     path("download-certificate/<int:child_id>/<int:batch_id>/", views.download_certificate, name="download_certificate"),
      
 ]