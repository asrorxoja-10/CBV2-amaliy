from django.urls import path
from .views import (
    MaqolaListView,
    MaqolaDetailView,
    MaqolaCreateView,
    MaqolaUpdateView,
    MaqolaDeleteView
)

urlpatterns = [
    path('', MaqolaListView.as_view(), name='kitob_list'),
    path('maqola/<int:pk>/', MaqolaDetailView.as_view(), name='kitob_detail'),
    path('maqola/yangi/', MaqolaCreateView.as_view(), name='kitob_create'),
    path('maqola/<int:pk>/tahrir/', MaqolaUpdateView.as_view(), name='kitob_update'),
    path('maqola/<int:pk>/ochir/', MaqolaDeleteView.as_view(), name='kitob_delete'),
]