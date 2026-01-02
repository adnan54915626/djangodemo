from django.shortcuts import render, redirect
from .models import Todo

def index(request):
    todos = Todo.objects.all()

    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Todo.objects.create(title=title)
        return redirect('/')

    return render(request, 'todo/index.html', {'todos': todos})
