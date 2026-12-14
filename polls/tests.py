from django.test import TestCase
from django.utils import timezone
from .models import Question


class QuestionModelTests(TestCase):

    def test_question_str_returns_question_text(self):
        question = Question.objects.create(
            question_text="Pregunta de prueba Rosales",
            pub_date=timezone.now()
        )

        self.assertEqual(str(question), "Pregunta de prueba Rosales")
