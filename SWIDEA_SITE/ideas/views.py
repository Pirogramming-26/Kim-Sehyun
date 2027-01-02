from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import IdeaForm
from .models import Idea, IdeaStar


def idea_list(request):
    sort = request.GET.get('sort', 'latest')
    ideas = Idea.objects.select_related('devtool').annotate(star_count=Count('stars'))

    if sort == 'star':
        ideas = ideas.order_by('-star_count', '-created_at')
    elif sort == 'name':
        ideas = ideas.order_by('title')
    elif sort == 'oldest':
        ideas = ideas.order_by('created_at')
    else:
        sort = 'latest'
        ideas = ideas.order_by('-created_at')

    paginator = Paginator(ideas, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    starred_ids = set()
    if request.user.is_authenticated:
        starred_ids = set(
            IdeaStar.objects.filter(user=request.user).values_list('idea_id', flat=True)
        )

    context = {
        'page_obj': page_obj,
        'current_sort': sort,
        'starred_ids': starred_ids,
    }
    return render(request, 'ideas/list.html', context)


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect('ideas:detail', pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, 'ideas/form.html', {'form': form, 'is_update': False})


def idea_detail(request, pk):
    idea = get_object_or_404(Idea.objects.select_related('devtool'), pk=pk)
    is_starred = False
    if request.user.is_authenticated:
        is_starred = IdeaStar.objects.filter(user=request.user, idea=idea).exists()

    return render(request, 'ideas/detail.html', {'idea': idea, 'is_starred': is_starred})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            idea = form.save()
            return redirect('ideas:detail', pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)
    return render(request, 'ideas/form.html', {'form': form, 'is_update': True})


@login_required
@require_POST
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    idea.delete()
    return redirect('ideas:list')


@login_required
@require_POST
def toggle_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:
        star.delete()
        is_starred = False
    else:
        is_starred = True

    return JsonResponse({
        'is_starred': is_starred,
        'star_count': idea.stars.count(),
    })


@login_required
@require_POST
def adjust_interest(request, pk, action):
    idea = get_object_or_404(Idea, pk=pk)
    if action == 'plus':
        idea.interest += 1
    elif action == 'minus':
        idea.interest -= 1
    else:
        return JsonResponse({'error': 'Invalid action'}, status=400)

    idea.save(update_fields=['interest'])
    return JsonResponse({'interest': idea.interest})

