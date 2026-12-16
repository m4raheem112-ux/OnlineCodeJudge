
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from problems.models import Problem
from submissions.models import Submission

User = get_user_model()


class SubmissionTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username="student1",
            email="student1@test.com",
            password="Test12345",
            role="STUDENT"
        )

        self.other_student = User.objects.create_user(
            username="student2",
            email="student2@test.com",
            password="Test12345",
            role="STUDENT"
        )

        self.problem = Problem.objects.create(
            title="Test Addition",
            slug="test-addition",
            description="Add two numbers",
            input_format="Two integers",
            output_format="Their sum",
            created_by=self.student,
            is_published=True
        )

        self.submission = Submission.objects.create(
            user=self.student,
            problem=self.problem,
            language="JAVA",
            source_code="public class Main {}",
            verdict="ACCEPTED"
        )

    def test_submission_creation(self):
        self.assertEqual(self.submission.verdict, "ACCEPTED")
        self.assertEqual(self.submission.language, "JAVA")

    def test_submission_belongs_to_student(self):
        self.assertEqual(self.submission.user, self.student)

    def test_student_can_view_own_submission(self):
        self.client.force_login(self.student)

        response = self.client.get(
            reverse(
                "submissions:submission_detail",
                args=[self.submission.id]
            )
        )

        self.assertEqual(response.status_code, 200)

    def test_student_cannot_view_other_submission(self):
        self.client.force_login(self.other_student)

        response = self.client.get(
            reverse(
                "submissions:submission_detail",
                args=[self.submission.id]
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_anonymous_user_cannot_view_submission(self):
        response = self.client.get(
            reverse(
                "submissions:submission_detail",
                args=[self.submission.id]
            )
        )

        self.assertEqual(response.status_code, 302)
