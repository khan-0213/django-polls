from django.urls import path
from .views import vote, PollListView, PollDetailView, PollResultView, PollCreateView, PollUpdateView


urlpatterns = [
    path('', PollListView.as_view(), name='poll_list'),
    path('create/', PollCreateView.as_view(), name='create'),
    path('<int:pk>/', PollDetailView.as_view(), name='poll_detail'),
    path('<int:pk>/vote/', vote, name='vote'),
    path('<int:pk>/results/', PollResultView.as_view(), name='poll_results'),
    path('<int:pk>/edit/', PollUpdateView.as_view(), name='edit'),
]