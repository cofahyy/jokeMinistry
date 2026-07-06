import logging


class TestLogging:
    """Verify that route handlers emit structured log events."""

    def test_login_emits_log_event(self, client, caplog):
        """
        GIVEN a registered user
        WHEN they POST valid credentials to /login
        THEN an INFO log entry with event 'login_success' should be emitted

        Level: HAPPY PATH
        """
        client.post("/register", json={
            "username": "testuser",
            "password": "testpass"
        })

        with caplog.at_level(logging.INFO):
            response = client.post("/login", json={
                "username": "testuser",
                "password": "testpass"
            })

        assert response.status_code == 200
        assert any(
            record.levelname == "INFO" and
            hasattr(record, "event") and
            record.event == "login_success" and
            hasattr(record, "user_id")
            for record in caplog.records
        )

    def test_login_failure_emits_warning(self, client, caplog):
        """
        GIVEN invalid login credentials
        WHEN the user POSTs to /login
        THEN a WARNING log entry with event 'login_failure' should be emitted

        Level: ERROR CASE
        """
        with caplog.at_level(logging.WARNING, logger="app"):
            response = client.post("/login", json={
                "username": "wronguser",
                "password": "wrongpass"
            })

        assert response.status_code == 401
        assert any(
            record.levelname == "WARNING" and
            hasattr(record, "event") and
            record.event == "login_failure"
            for record in caplog.records
        )

    def test_rating_created_emits_log_event(self, authenticated_client,
                                            sample_joke, caplog):
        """
        GIVEN a logged-in user and an existing joke
        WHEN they POST a rating to /jokes/<id>/ratings
        THEN an INFO log entry with event 'rating_created' and joke_id should be emitted

        Level: HAPPY PATH
        """
        with caplog.at_level(logging.INFO, logger="app"):
            response = authenticated_client.post(
                f"/jokes/{sample_joke}/ratings",
                json={
                    "funniness": 5,
                    "appropriateness": 4,
                    "originality": 3
                }
            )

        assert response.status_code == 201
        assert any(
            record.levelname == "INFO" and
            hasattr(record, "event") and
            record.event == "rating_created" and
            hasattr(record, "joke_id")
            for record in caplog.records
        )