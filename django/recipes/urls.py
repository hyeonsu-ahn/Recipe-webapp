from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('recipe/new/', views.recipe_new, name='recipe_new'),
    path('recipe/<int:pk>/', views.detail, name='detail'),
    path('recipe/<int:pk>/edit/', views.recipe_edit, name='recipe_edit'),
    path('recipe/<int:pk>/delete/', views.recipe_delete, name='recipe_delete'),
    path('recipe/<int:pk>/comment/', views.comment_add, name='comment_add'),
    path('comment/<int:pk>/delete/', views.comment_delete, name='comment_delete'),
    path('recipe/<int:pk>/like/', views.recipe_like, name='recipe_like'),
]
