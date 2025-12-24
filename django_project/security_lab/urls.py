from django.urls import path
from .views import home, ids

urlpatterns = [
    path('', home),
    path('ids/', ids),
]
