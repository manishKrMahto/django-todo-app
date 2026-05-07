from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from todo_app.models import Task

# Create your views here.
def addtask(request):
    entered_task = request.POST['userEnteredTask']
    Task.objects.create(task = entered_task)
    return redirect("home")

def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_as_undone(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.is_completed = False
    task.save()
    return redirect('home')

def edit_task(request, pk):
    task_obj = get_object_or_404(Task, pk = pk)
    
    if request.method == 'POST':
        new_task = request.POST['updatedTask']
        task_obj.task = new_task
        task_obj.save()
        return redirect('home')
    else:
        context = {
            'old_task':task_obj,
        }
        
        return render(request, 'edit_task.html', context)

def delete_task(request , pk):
    task = get_object_or_404(Task, pk = pk)
    task.delete()
    return redirect('home')
