from django.test import TestCase
from .utlis import add
class AddTestCase(TestCase):
    def test_add(self):
        self.assertEqual(add(2,3),7)
# Create your tests here.
class NotesTestCase(TestCase):
    def test_notes(self):
        res=self.client.post(reverse('notes:add'),{
        "title":"test title",
        "content":"test content"
    })
    self.assertEqual(res.status_code,200)
    reshome=self.client.get(res.url)
    self.assertContains(reshome,"test title")
        
        