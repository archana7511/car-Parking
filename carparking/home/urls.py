from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    
    path('', views.index,name="index"),
    path('index/', views.index,name="index"),
    path("user_login/",views.user_login,name="user_login"),
    path("user_registration/",views.user_registration,name="user_registration"),
    path("login_action/",views.login_action,name="login_action"),
    path("user_action/",views.user_action,name="user_action"),
    path("admin_home/",views.admin_home,name="admin_home"),
    path("user_home/",views.user_home,name="user_home"),
    path('feedback/',views.feedback,name="feedback"), 
    path('reply_feedback/',views.reply_feedback,name="reply_feedback"), 
    path("user_logout/",views.user_logout,name="user_logout"),
    path("admin_logout/",views.admin_logout,name="admin_logout"),
    path("profile/",views.profile,name="profile"),
    path("manage-slots/", views.manage_slots, name="manage_slots"),   
    path("edit-slot/<int:slot_id>/", views.edit_slot, name="edit_slot"),   
    path("delete-slot/<int:slot_id>/", views.delete_slot, name="delete_slot"), 
   
  


    path("admin_view/", views.admin_view, name="admin_view"),
    path("admin_home/update-booking/<int:booking_id>/", views.update_booking_status, name="update_booking_status"),



    # User
    path("view_slots/", views.view_slots, name="view_slots"),
    path("book_slot/<int:slot_id>/", views.book_slot, name="book_slot"),
    path("my_bookings/", views.my_bookings, name="my_bookings"),

 

   



    path("admin_confirmed_bookings/", views.admin_confirmed_bookings, name="admin_confirmed_bookings"),
    path("update_booking_time/<int:booking_id>/", views.update_booking_time, name="update_booking_time"),









 
    path('admin_confirmed_bookings/', views.admin_confirmed_bookings, name='admin_confirmed_bookings'),





    path("user_time/", views.user_time, name="user_time"),


    path('user_list/', views.user_list, name='user_list'),



 




]


 





   
   
   


