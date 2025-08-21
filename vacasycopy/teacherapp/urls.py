from django.urls import path, include
from .import views

urlpatterns = [
  path('addbatch/',views.add_batch, name='add_batch'),
  path('delete-batch/<int:batch_id>/',views.delete_batch, name='delete_batch'),
  path('set_schedule/<int:batch_id>/',views.set_schedule, name='set_schedule'),
 path('delete_schedule/<int:schedule_id>/',views.delete_schedule, name='delete_schedule'),
  path('update-profile/',views.update_teacher_profile, name='update_teacher_profile'),
    path('teacher_batches/',views.teacher_batches, name='teacher_batches'),
      path('student-progress/', views.student_progress, name='student_progress'),
    path('add-progress/', views.add_progress, name='add_progress'),
     path('payment/<int:child_id>/<int:batch_id>/', views.teacher_payment, name='teacher_payment'),
       path('classlink/', views.classlink, name='classlink'),
        path('batch_schedule/<int:batch_id>/', views.batch_schedule, name='batch_schedule'),
          path('save_meeting_link/', views.save_meeting_link, name='save_meeting_link'),
    path('update_meeting_link/', views.update_meeting_link, name='update_meeting_link'),
        path('delete_class_link/<int:link_id>/',views.delete_class_link, name='delete_class_link'), 
        path('teacherhome/', views.teacherhome, name="teacherhome"),
        path('get_class_links/', views.get_class_links, name='get_class_links'),
         path('startclass/', views.startclass, name='startclass'),


# aipart 30/3/25

    # ... your existing URLs ...
    path('video_feed/', views.video_feed, name='video_feed'),
    path('start_attendance/', views.start_attendance, name='start_attendance'),
    path('stop_attendance/', views.stop_attendance, name='stop_attendance'),
    path('attendance_report/', views.attendance_report, name='attendance_report'),
    path('stop_camera/', views.stop_camera, name='stop_camera'),
    path('attendance_status/', views.attendance_status, name='attendance_status'),
    path('attendance_report/', views.attendance_report, name='attendance_report'),

     path('issue-certificate/', views.issue_certificate, name='issue_certificate'),
]
