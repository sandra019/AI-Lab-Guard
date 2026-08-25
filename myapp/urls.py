from django.contrib import admin
from django.urls import path,include

from myapp import views

urlpatterns = [
     path('home/',views.home),
     path('login_get/',views.login_get),
     path('login_post/',views.login_post),
     path('logout/',views.logout_view),

# ADMIN

     path('admin_home/',views.admin_home),

     path('admin_view_profile/', views.admin_view_profile),

     path('admin_change_password',views.admin_change_password),
     path('admin_change_password_post',views.admin_change_password_post),


     path('admin_add_dept_get',views.admin_add_dept_get),
     path('admin_add_dept_post',views.admin_add_dept_post),

     path('admin_edit_dept_get/<id>/', views.admin_edit_dept_get),
     path('admin_edit_dept_post', views.admin_edit_dept_post),

     path('admin_delete_dept_get/<id>/',views.admin_delete_dept_get),



     path('admin_add_course_get',views.admin_add_course_get),
     path('admin_add_course_post',views.admin_add_course_post),

     path('admin_edit_course_get/<id>/',views.admin_edit_course_get),
     path('admin_edit_course_post/',views.admin_edit_course_post),

     path('admin_delete_course_get/<id>/',views.admin_delete_course_get),



     path('admin_add_lab_get',views.admin_add_lab_get),
     path('admin_add_lab_post',views.admin_add_lab_post),

     path('admin_edit_lab_get/<id>/', views.admin_edit_lab_get),
     path('admin_edit_lab_post', views.admin_edit_lab_post),

     path('admin_delete_lab_get/<id>/',views.admin_delete_lab_get),



     path('admin_add_sub_get',views.admin_add_sub_get),
     path('admin_add_sub_post', views.admin_add_sub_post),

     path('admin_edit_sub_get/<id>/', views.admin_edit_sub_get),
     path('admin_edit_sub_post', views.admin_edit_sub_post),

     path('admin_delete_sub_get/<id>/',views.admin_delete_sub_get),



     path('admin_add_student_get',views.admin_add_student_get),
     path('admin_add_student_post',views.admin_add_student_post),

     path('admin_edit_student_get/<id>/', views.admin_edit_student_get),
     path('admin_edit_student_post', views.admin_edit_student_post),

     path('admin_delete_student_get/<id>/', views.admin_delete_student_get),



     path('admin_add_tutor_get', views.admin_add_tutor_get),
     path('admin_add_tutor_post',views.admin_add_tutor_post),

     path('admin_edit_tutor_get/<id>/', views.admin_edit_tutor_get),
     path('admin_edit_tutor_post', views.admin_edit_tutor_post),

     path('admin_delete_tutor_get/<id>/', views.admin_delete_tutor_get),



     path('admin_add_lab_assistants_get',views.admin_add_lab_assistants_get),
     path('admin_add_lab_assistants_post',views.admin_add_lab_assistants_post),

     path('admin_edit_lab_assistants_get/<id>/', views.admin_edit_lab_assistants_get),
     path('admin_edit_lab_assistants_post', views.admin_edit_lab_assistants_post),

     path('admin_delete_lab_assistants_get/<id>/', views.admin_delete_lab_assistants_get),


     path('admin_view_dept', views.admin_view_dept),
     path('admin_view_course', views.admin_view_course),
     path('admin_view_lab', views.admin_view_lab),
     path('admin_view_sub', views.admin_view_sub),
     path('admin_view_student', views.admin_view_student),
     path('admin_view_lab_assistants',views.admin_view_lab_assistants),
     path('admin_view_tutor',views.admin_view_tutor),
     path('admin_view_tutor_per',views.admin_view_tutor_per),
     path('admin_view_system_details',views.admin_view_system_details),
     path('admin_view_scheduled_lab',views.admin_view_scheduled_lab),
     path('admin_view_allocated_labs',views.admin_view_allocated_labs),
     path('admin_view_allocated_sub',views.admin_view_allocated_sub),

     path('view_app_logs',views.admin_view_app_logs),
     path('view_file_logs',views.admin_view_file_logs),
     path('bulk_delete_logs',views.bulk_delete_logs),
     path('bulk_delete_file_logs',views.bulk_delete_file_logs),

     path('admin_allocate_lab_get',views.admin_allocate_lab_get),
     path('admin_allocate_lab_post',views.admin_allocate_lab_post),

     path('admin_assign_sub_get',views.admin_assign_sub_get),
     path('admin_assign_sub_post',views.admin_assign_sub_post),

     path('admin_schedule_lab_get',views.admin_schedule_lab_get),
     path('admin_schedule_lab_post',views.admin_schedule_lab_post),


# TUTOR

     path('tutor_home', views.tutor_home),

     path('tutor_change_password',views.tutor_change_password),
     path('tutor_change_password_post',views.tutor_change_password_post),

     path('tutor_edit_profile_get/<id>',views.tutor_edit_profile_get),
     path('tutor_edit_profile_post',views.tutor_edit_profile_post),
     path('tutor_view_profile',views.tutor_view_profile),
     path('tutor_view_student_list',views.tutor_view_student_list),
     path('tutor_view_alloc_sub',views.tutor_view_alloc_sub),
     path('tutor_view_complaints',views.tutor_view_complaints),
     path('tutor_send_reply_get/<id>/',views.tutor_send_reply_get),
     path('tutor_send_reply_post',views.tutor_send_reply_post),
     path('tutor_delete_complaint_get/<id>/', views.tutor_delete_complaint_get),
     path('tutor_view_scheduled_lab',views.tutor_view_scheduled_lab),
     path('tutor_view_attendance_history', views.tutor_view_attendance_history),

# LAB ASSISTANTS

     path('labassist_home',views.labassist_home),

     path('labassist_change_password',views.labassist_change_password),
     path('labassist_change_password_post',views.labassist_change_password_post),

     path('labassist_add_system_get', views.labassist_add_system_get),
     path('labassist_add_system_post', views.labassist_add_system_post),

     path('labassist_delete_system_get/<id>/', views.labassist_delete_system_get),

     path('labassist_alloc_systtostu_get', views.labassist_alloc_systtostu_get),
     path('labassist_alloc_systtostu_post', views.labassist_alloc_systtostu_post),

     path('labassist_edit_profile_get/<id>',views.labassist_edit_profile_get),
     path('labassist_edit_profile_post',views.labassist_edit_profile_post),
     path('labassist_view_profile',views.labassist_view_profile),
     path('labassist_view_stu_list',views.labassist_view_stu_list),
     path('labassist_view_alloc_labs',views.labassist_view_alloc_labs),
     path('labassist_view_allocated_sys', views.labassist_view_allocated_sys),
     path('labassist_view_system',views.labassist_view_system),
     path('labassist_view_scheduled_lab',views.labassist_view_scheduled_lab),
     path('labassist_view_help',views.labassist_view_help),
     path('labassist_resolve_help/<int:help_id>/', views.labassist_resolve_help, name='labassist_resolve_help'),
     path('labassist_view_app_logs',views.labassist_view_app_logs),
     path('labassist_view_file_logs',views.labassist_view_file_logs),

     path('delete_file_logs', views.delete_file_logs, name='delete_file_logs'),
     path('delete_app_logs', views.delete_app_logs, name='delete_app_logs'),


# STUDENT

     path('student_home',views.student_home),

     path('student_change_password',views.student_change_password),
     path('student_change_password_post',views.student_change_password_post),

     path('student_edit_profile_get/<id>',views.student_edit_profile_get),
     path('student_edit_profile_post',views.student_edit_profile_post),
     path('student_view_profile',views.student_view_profile),
     path('student_view_system_info',views.student_view_system_info),

     path('student_send_complaints_get',views.student_send_complaints_get),
     path('student_send_complaints_post',views.student_send_complaints_post),
     path('student_view_replies',views.student_view_replies),
     path('student_send_feedbacks_get',views.student_send_feedbacks_get),
     path('student_send_feedbacks_post',views.student_send_feedbacks_post),

     path('student_view_assigned_subject',views.student_view_assigned_subject),
     path('student_view_assigned_lab',views.student_view_assigned_lab),

     path('student_view_lab_schedules',views.student_view_lab_schedules),

     path('student_send_help_get',views.student_send_help_get),

     path('face_check', views.face_check),
     path('student_view_attendance_history', views.student_view_attendance_history),
     # path('verify_person/', views.face_reco),
     # path('window_get_problems/', views.window_get_problems),
     # path('window_ins_applogs/',views.window_ins_applogs),
     # path('window_ins_filelogs/',views.window_ins_filelogs),
     # path('window_get_blockapps/',views.window_get_blockapps),

     path('log_activity_api/', views.log_activity_api, name='log_activity_api'),

]
