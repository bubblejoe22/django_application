from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    TextRecord.objects.create(content="Hello from Django!")
    return HttpResponse("Record added successfully.")

def show_records(request):
    records = TextRecord.objects.all()
    output = "<br>".join([r.content for r in records])
    return HttpResponse(output)

