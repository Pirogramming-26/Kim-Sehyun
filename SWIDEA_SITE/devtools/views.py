from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import DevToolForm
from .models import DevTool


def devtool_list(request):
    devtools = DevTool.objects.all()
    return render(request, 'devtools/list.html', {'devtools': devtools})


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect('devtools:detail', pk=devtool.pk)
    else:
        form = DevToolForm()
    return render(request, 'devtools/form.html', {'form': form, 'is_update': False})


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.ideas.all()
    return render(request, 'devtools/detail.html', {'devtool': devtool, 'ideas': ideas})


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            devtool = form.save()
            return redirect('devtools:detail', pk=devtool.pk)
    else:
        form = DevToolForm(instance=devtool)
    return render(request, 'devtools/form.html', {'form': form, 'is_update': True})


@login_required
@require_POST
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    devtool.delete()
    return redirect('devtools:list')
