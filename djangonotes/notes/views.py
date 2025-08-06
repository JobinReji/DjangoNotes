from django.shortcuts import render, redirect
from .models import Note

def index(request):
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Note.objects.create(content=content)
            return redirect('/')
    notes = Note.objects.all()
    return render(request, 'index.html', {'notes': notes})

def delete_note(request, note_id):
    Note.objects.filter(id=note_id).delete()
    return redirect('/')

# Create your views here.
