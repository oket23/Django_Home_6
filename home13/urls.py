from django.urls import path
from . import views

urlpatterns = [
    path('app-review/', views.app_review_view, name='app_review'),
    path('book-review/', views.book_review_view, name='book_review'),
    path('person-search/', views.person_search_view, name='person_search'),
]