from django.urls import path
from .views import ChatView, RecipeView, SingleView

urlpatterns = [
    path('chat/',ChatView.as_view(),name='chatbot'),
    path('recipes/',RecipeView.as_view(),name='all_recipes'),
    path('recipes/<int:pk>/',SingleView.as_view(),name='single_recipe')
]

