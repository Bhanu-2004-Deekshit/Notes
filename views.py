from django.http import HttpResponse
from django.shortcuts import render
from notes.models import Note

def home(req):
  notes = Note.objects.all()
  context = {
    'notes' : notes
  }
  return render(req,'home.html',context)