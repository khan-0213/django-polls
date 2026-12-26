from django.urls import path
from .views import vote, PollListView, PollDetailView, PollResultView, PollCreateView, PollUpdateView, PollDeleteView, register


urlpatterns = [
    path('', PollListView.as_view(), name='poll_list'),
    path('register/', register, name='register'),
    path('create/', PollCreateView.as_view(), name='poll_create'),
    path('<int:pk>/', PollDetailView.as_view(), name='poll_detail'),
    path('<int:pk>/vote/', vote, name='vote'),
    path('<int:pk>/results/', PollResultView.as_view(), name='poll_results'),
    path('<int:pk>/edit/', PollUpdateView.as_view(), name='poll_edit'),
    path('<int:pk>/delete/', PollDeleteView.as_view(), name='poll_delete'),
]