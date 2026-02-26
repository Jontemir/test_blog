from django.urls import path
from .views import HomePageView, AboutPageView, ContactsPageView, TopPageView

urlpatterns = [
    path('top/', TopPageView.as_view(), name='top' ),
    path('contacts/', ContactsPageView.as_view(), name='contacts'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('', HomePageView.as_view(), name='home')
]