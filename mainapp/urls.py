from django.urls import path
from .views import home, about, update_student, delete_student

urlpatterns = [
    path('', home),
    path('about/', about),
    path('update/<int:id>/', update_student),
    path('delete/<int:id>/', delete_student),
]
