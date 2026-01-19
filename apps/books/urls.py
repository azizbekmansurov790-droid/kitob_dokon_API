
from django.urls import path
from .views import bookListAPIView, bookDetailAPIView, bookCreateAPIView, bookUpdateAPIView, bookDeleteAPIView
from .views import bookListCreateAPIView,  bookRUDAPIView
urlpatterns = [
    path('books/', bookListAPIView.as_view()),
    path('books/<int:pk>/', bookDetailAPIView.as_view()),
    path('books/create/', bookCreateAPIView.as_view()),
    path('books/<int:pk>/update/', bookUpdateAPIView.as_view()),
    path('books/<int:pk>/delete/', bookDeleteAPIView.as_view()),
    path('books/<int:pk>/rud/', bookRUDAPIView.as_view()),
    path('books/list/create/', bookListCreateAPIView.as_view()),



]



