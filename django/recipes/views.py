from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Recipe, Comment, Like
from .forms import RecipeForm, CommentForm


def index(request):
    recipes = Recipe.objects.all()

    category = request.GET.get('category', '')
    if category:
        recipes = recipes.filter(category=category)

    q = request.GET.get('q', '')
    if q:
        recipes = recipes.filter(Q(title__icontains=q) | Q(ingredients__icontains=q))

    context = {
        'recipes': recipes,
        'selected_category': category,
        'search_query': q,
        'categories': Recipe.CATEGORY_CHOICES,
    }
    return render(request, 'recipes/index.html', context)


def detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    comments = recipe.comments.all()
    comment_form = CommentForm()

    session_key = request.session.session_key
    if not session_key:
        request.session.create()
        session_key = request.session.session_key

    user_liked = Like.objects.filter(recipe=recipe, session_key=session_key).exists()
    ingredients_list = [i.strip() for i in recipe.ingredients.split('\n') if i.strip()]
    steps_list = [s.strip() for s in recipe.steps.split('\n') if s.strip()]

    context = {
        'recipe': recipe,
        'comments': comments,
        'comment_form': comment_form,
        'user_liked': user_liked,
        'ingredients_list': ingredients_list,
        'steps_list': steps_list,
    }
    return render(request, 'recipes/detail.html', context)


def recipe_new(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save()
            return redirect('detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    return render(request, 'recipes/form.html', {'form': form, 'action': '등록'})


def recipe_edit(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipes/form.html', {'form': form, 'action': '수정', 'recipe': recipe})


def recipe_delete(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        recipe.delete()
        return redirect('index')
    return render(request, 'recipes/confirm_delete.html', {'recipe': recipe})


def comment_add(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.recipe = recipe
            comment.save()
    return redirect('detail', pk=pk)


def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    recipe_pk = comment.recipe.pk
    if request.method == 'POST':
        comment.delete()
    return redirect('detail', pk=recipe_pk)


def recipe_like(request, pk):
    if request.method == 'POST':
        recipe = get_object_or_404(Recipe, pk=pk)

        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key

        like, created = Like.objects.get_or_create(recipe=recipe, session_key=session_key)
        if created:
            recipe.likes_count += 1
            recipe.save()
        else:
            like.delete()
            recipe.likes_count = max(0, recipe.likes_count - 1)
            recipe.save()

        return redirect('detail', pk=pk)
    return redirect('detail', pk=pk)
