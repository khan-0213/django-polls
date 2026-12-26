from django.forms import BaseInlineFormSet, inlineformset_factory
from django.core.exceptions import ValidationError
from .models import Poll, Choice


class BaseChoiceFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        count = 0
        for form in self.forms:
            if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                count += 1
        if count < 2:
            raise ValidationError("Kamida 2 ta variant kiriting")


ChoiceFormSet = inlineformset_factory(
    Poll,
    Choice,
    formset=BaseChoiceFormSet,
    fields=['text'],
    extra=3,
    can_delete=False,
)