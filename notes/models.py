from django.db import models


class Note(models.Model):
    """Represent a sticky note with a title, content and creation date."""

    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return the title as the string representation of the note."""
        return self.title
