from app.extensions import db as _db
from app.models import User, Joke


class TestJokeCountEndpoint:
    """Tests for GET /api/v1/jokes/count"""

    def test_joke_count_returns_200(self, client):
        """
        GIVEN an application with the API v1 blueprint registered
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response status code should be 200

        Level: HAPPY PATH
        """
        response = client.get("/api/v1/jokes/count")
        assert response.status_code == 200

    def test_joke_count_returns_envelope(self, client, app):
        """
        GIVEN an application with jokes in the database
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response body should contain 'data' with an integer 'count'
        AND the response body should contain 'status' equal to 'ok'

        Level: HAPPY PATH
        """
        with app.app_context():
            user = User(username="countuser")
            user.set_password("testpass")
            _db.session.add(user)
            _db.session.commit()

            joke = Joke(
                text="Why did the joke pass the test?",
                submitted_by=user.id
            )
            _db.session.add(joke)
            _db.session.commit()

        response = client.get("/api/v1/jokes/count")
        body = response.get_json()

        assert body["status"] == "ok"
        assert isinstance(body["data"]["count"], int)
        assert body["data"]["count"] == 1

    def test_joke_count_zero_when_empty(self, client):
        """
        GIVEN an application with no jokes in the database
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response should return count equal to 0
        AND the response should still be successful

        Level: EDGE CASE
        """
        response = client.get("/api/v1/jokes/count")
        body = response.get_json()

        assert response.status_code == 200
        assert body["status"] == "ok"
        assert body["data"]["count"] == 0

    def test_joke_count_wrong_method_returns_405(self, client):
        """
        GIVEN the joke count endpoint only supports GET
        WHEN the client sends POST /api/v1/jokes/count
        THEN the response status code should be 405
        AND the response body should use the standard error envelope

        Level: ERROR CASE
        """
        response = client.post("/api/v1/jokes/count")
        body = response.get_json()

        assert response.status_code == 405
        assert body["error"]["code"] == "METHOD_NOT_ALLOWED"


def test_get_jokes_returns_200(client):
    """
    GIVEN an application with the API v1 blueprint registered
    WHEN the client sends GET /api/v1/jokes
    THEN the response status code should be 200

    Level: HAPPY PATH
    """
    response = client.get('/api/v1/jokes')
    assert response.status_code == 200


def test_get_jokes_returns_envelope(client):
    """
    GIVEN an application with jokes in the database
    WHEN the client sends GET /api/v1/jokes
    THEN the response body should contain 'data.jokes' as a list
         and 'status' == 'ok'

    Level: HAPPY PATH
    """
    response = client.get('/api/v1/jokes')
    body = response.get_json()
    assert body["status"] == "ok"
    assert isinstance(body["data"]["jokes"], list)


def test_get_jokes_fields_are_filtered(client, sample_joke):
    """
    GIVEN a joke exists in the database
    WHEN the client sends GET /api/v1/jokes
    THEN each joke object should contain only 'id', 'text', and 'author'
         — no 'user_id', 'created_at', or other internal fields

    Level: EDGE CASE
    """
    response = client.get('/api/v1/jokes')
    body = response.get_json()
    joke = body["data"]["jokes"][0]
    assert set(joke.keys()) == {"id", "text", "author"}


def test_get_jokes_wrong_method_returns_405(client):
    """
    GIVEN the API v1 blueprint is registered
    WHEN the client sends DELETE /api/v1/jokes
    THEN the response status code should be 405

    Level: ERROR CASE
    """
    response = client.delete('/api/v1/jokes')
    assert response.status_code == 405