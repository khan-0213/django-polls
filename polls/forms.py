from django.forms import inlineformset_factory
from .models import Poll, Choice


ChoiceFormSet = inlineformset_factory(
    Poll,
    Choice,
    fields=['text'],
    extra=3,
    can_delete=False,
)