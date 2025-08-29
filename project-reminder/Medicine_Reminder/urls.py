from django.urls import path
from reminder import views

urlpatterns = [
    path('', views.login_view, name='login'),         # Default route → login
    path('login/', views.login_view, name='login'),   # Login page
    path('signup/', views.signup_view, name='signup'),# Signup page
    path('home/', views.home, name='home'),           # Home page after login
    path('logout/', views.logout_view, name='logout'),
    path('create-profile/', views.create_profile, name='profile'),
    path('add-medicine/<int:profile_id>/', views.add_medicine, name='add_medicine'),
    path('medicine/delete/<int:pk>/', views.delete_medicine, name='delete_medicine'),
]