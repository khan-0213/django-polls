from django.urls import path
from .views import PollListView, PollDetailView, PollResultView, vote


urlpatterns = [
    path('', PollListView.as_view(), name='poll_list'),
    path('<int:pk>/', PollDetailView.as_view(), name='poll_detail'),
    path('<int:pk>/vote/', vote, name='vote'),
    path('<int:pk>/results/', PollResultView.as_view(), name='poll_results'),
]