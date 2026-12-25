from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import F
from django.views.generic import ListView, DetailView
from .models import Poll, Choice

# Create your views here.



class PollListView(ListView):
    model = Poll
    template_name = 'polls/poll_list.html'
    context_object_name = 'polls'

    def get_queryset(self):
        return Poll.objects.filter(is_active=True)


class PollDetailView(DetailView):
    model = Poll
    template_name = 'polls/poll_detail.html'
    context_object_name = 'poll'

    def get_queryset(self):
        return Poll.objects.filter(is_active=True)


class PollResultView(DetailView):
    model = Poll
    template_name = 'polls/poll_results.html'
    context_object_name = 'poll'

    def get_queryset(self):
        return Poll.objects.filter(is_active=True)




def vote(request, pk):
    poll = get_object_or_404(Poll, pk=pk, is_active=True)
    if request.method == "POST":
        choice_id = request.POST.get('choice')
        choice = get_object_or_404(Choice, pk=choice_id, poll=poll)
        Choice.objects.filter(pk=choice.pk).update(votes=F('votes') + 1)
    return redirect('poll_results', pk=poll.pk)

