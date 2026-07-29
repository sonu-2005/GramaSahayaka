from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('zoom/', views.zoom, name='zoom'),
    path('help/', views.help, name='help'),
    path('submit-request/', views.submit_request, name='submit_request'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('track/', views.track_request, name='track'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('emergency/', views.emergency, name='emergency'),
]
