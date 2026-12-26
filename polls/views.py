from django.shortcuts import redirect, get_object_or_404, render
from django.urls import reverse_lazy
from django.db.models import F
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Poll, Choice, Vote
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction, IntegrityError
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .forms import ChoiceFormSet
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', context={'form':form})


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


class PollCreateView(LoginRequiredMixin, CreateView):
    model = Poll
    fields = ['question', 'is_active']
    template_name = 'polls/poll_form.html'
    success_url = reverse_lazy('poll_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset'] = ChoiceFormSet(self.request.POST)
        else:
            context['formset'] = ChoiceFormSet()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']
        form.instance.created_by = self.request.user
        if formset.is_valid():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
            return redirect(self.success_url)
        return self.render_to_response(self.get_context_data(form=form))

class PollUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Poll
    fields = ['question', 'is_active']
    template_name = 'polls/poll_form.html'
    success_url = reverse_lazy('poll_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset'] = ChoiceFormSet(self.request.POST, instance=self.object)
        else:
            context['formset'] = ChoiceFormSet(instance=self.object)
        return context
    
    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']
        if formset.is_valid():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
            return redirect(self.success_url)
        return self.render_to_response(self.get_context_data(form=form))

    def test_func(self):
        poll = self.get_object()
        return poll.created_by == self.request.user


class PollDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Poll
    template_name = 'polls/poll_delete.html'
    success_url = reverse_lazy('poll_list')

    def test_func(self):
        return self.get_object().created_by == self.request.user


@login_required
def vote(request, pk):
    poll = get_object_or_404(Poll, pk=pk, is_active=True)

    if request.method == 'POST':
        choice_id = request.POST.get('choice')
        if not choice_id:
            messages.error(request, "Variant tanlang")
            return redirect('poll_detail', pk=poll.pk)

        choice = get_object_or_404(Choice, pk=choice_id, poll=poll)

        if Vote.objects.filter(user=request.user, poll=poll).exists():
            messages.error(request, "Siz bu so'rovnomaga ovoz bergansiz")
            return redirect('poll_results', pk=poll.pk)

        try:
            with transaction.atomic():
                Vote.objects.create(user=request.user, poll=poll, choice=choice)
                Choice.objects.filter(pk=choice.pk).update(votes=F('votes') + 1)
        except IntegrityError:
            messages.error(request, "Siz bu so'rovnomaga ovoz bergansiz")
            return redirect('poll_results', pk=poll.pk)

        messages.success(request, "Ovozingiz qabul qilindi")

    return redirect('poll_results', pk=poll.pk)

