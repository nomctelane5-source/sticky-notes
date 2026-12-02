
from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    """Test the storage and representation of sticky notes."""

    def setUp(self):
        """Create a sample note for model testing."""
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test sticky note."
        )

    def test_note_title(self):
        """Verify that the note title is stored correctly."""
        note = Note.objects.get(pk=self.note.pk)
        self.assertEqual(note.title, "Test Note")

    def test_note_content(self):
        """Verify that the note content is stored correctly."""
        note = Note.objects.get(pk=self.note.pk)
        self.assertEqual(note.content, "This is a test sticky note.")

    def test_note_string_representation(self):
        """Verify that the string representation returns the title."""
        self.assertEqual(str(self.note), "Test Note")


class NoteViewTest(TestCase):
    """Test the creation, reading, updating and deletion of notes."""

    def setUp(self):
        """Create a sample note for view testing."""
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test sticky note."
        )

    def test_note_list(self):
        """Verify that the notes list displays existing notes."""
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_detail(self):
        """Verify that an individual note displays correctly."""
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test sticky note.")

    def test_note_create_form(self):
        """Verify that the note creation form loads successfully."""
        response = self.client.get(reverse("note_create"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_note_create(self):
        """Verify that a valid new note is saved."""
        response = self.client.post(
            reverse("note_create"),
            {
                "title": "New Note",
                "content": "New note content."
            }
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(
            Note.objects.filter(
                title="New Note",
                content="New note content."
            ).exists()
        )

    def test_invalid_note(self):
        """Verify that an invalid note is not saved."""
        initial_count = Note.objects.count()
        response = self.client.post(
            reverse("note_create"),
            {"title": "", "content": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["form"].is_valid())
        self.assertEqual(Note.objects.count(), initial_count)

    def test_note_update_form(self):
        """Verify that the editing form contains existing note data."""
        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["form"].initial["title"],
            "Test Note"
        )
        self.assertEqual(
            response.context["form"].initial["content"],
            "This is a test sticky note."
        )

    def test_note_update(self):
        """Verify that changes to an existing note are saved."""
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {
                "title": "Updated Note",
                "content": "Updated content."
            }
        )
        self.assertRedirects(response, reverse("note_list"))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Note")
        self.assertEqual(self.note.content, "Updated content.")

    def test_note_delete_confirmation(self):
        """Verify that a note remains until deletion is confirmed."""
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response, "notes/note_confirm_delete.html"
        )
        self.assertTrue(
            Note.objects.filter(pk=self.note.pk).exists()
        )

    def test_note_delete(self):
        """Verify that a confirmed deletion removes the note."""
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(
            Note.objects.filter(pk=self.note.pk).exists()
        )
