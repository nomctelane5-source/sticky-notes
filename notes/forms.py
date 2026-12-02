from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """Provide a form for creating and editing sticky notes."""

    class Meta:
        """Define the model and fields used by the form."""

        model = Note
        fields = ["title", "content"]
