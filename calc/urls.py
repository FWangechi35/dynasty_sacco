from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('home/', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(
        template_name='calc/login.html',
        redirect_authenticated_user=True), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('parcels/', views.parcels, name='parcels'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("book/<int:trip_id>/", views.book_seat, name="book_seat"),
]