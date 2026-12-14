import unittest

from fastapi.testclient import TestClient

from src.comments.models import Comments
from src.core.dependencies import get_db
from src.main import app
from src.posts.models import Posts
from src.users.models import Users


class FakeQuery:
    def __init__(self, rows):
        self.rows = rows

    def all(self):
        return self.rows


class FakeSession:
    def __init__(self):
        self.posts = [
            Posts(
                id=1,
                title="Test post",
                body="Post body",
                user_id=2,
                comments=[
                    Comments(
                        id=3,
                        body="Test comment",
                        post_id=1,
                        user_id=2,
                    )
                ],
            )
        ]
        self.users = [Users(id=2, name="Test user", bio="User bio")]

    def query(self, model):
        if model is Posts:
            return FakeQuery(self.posts)
        if model is Users:
            return FakeQuery(self.users)
        raise AssertionError(f"Unexpected model: {model}")


class DomainRouteTests(unittest.TestCase):
    def setUp(self):
        self.db = FakeSession()
        app.dependency_overrides[get_db] = lambda: self.db
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.pop(get_db, None)

    def test_get_all_posts_includes_comments(self):
        response = self.client.get("/posts")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            [
                {
                    "id": 1,
                    "title": "Test post",
                    "body": "Post body",
                    "user_id": 2,
                    "comments": [
                        {
                            "id": 3,
                            "body": "Test comment",
                            "post_id": 1,
                            "user_id": 2,
                        }
                    ],
                }
            ],
        )

    def test_get_all_users_serializes_orm_models(self):
        response = self.client.get("/users")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            [{"id": 2, "name": "Test user", "bio": "User bio"}],
        )


if __name__ == "__main__":
    unittest.main()
