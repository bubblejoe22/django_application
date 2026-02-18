from django.urls import path
from .views import add_record, show_records

urlpatterns = [
    path('add/', add_record),
    path('show/', show_records),
]
