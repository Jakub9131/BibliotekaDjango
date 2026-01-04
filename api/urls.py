from django.urls import path
from .views import AuthorList, AuthorDetail, BookList, BookDetail

urlpatterns = [
    path('authors', AuthorList.as_view()),
    path('authors/<str:pk>', AuthorDetail.as_view()), # <--- TA LINIA JEST KLUCZOWA
    path('books', BookList.as_view()),
    path('books/<str:pk>', BookDetail.as_view()),
]