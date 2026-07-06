class TestRatings:

    # ---------- HAPPY PATH ----------
    def test_create_rating(self, authenticated_client, sample_joke):
        """
        GIVEN a logged-in user and a valid joke
        WHEN POSTing a valid rating
        THEN return 201 and rating data
        Level: HAPPY PATH
        """
        res = authenticated_client.post(
            f"/jokes/{sample_joke}/ratings",
            json={
                "funniness": 4,
                "appropriateness": 5,
                "originality": 3
            }
        )

        assert res.status_code == 201
        data = res.get_json()
        assert data["funniness"] == 4

    # ---------- EDGE CASE ----------
    def test_update_rating_changes_values(self, authenticated_client, sample_joke):
        """
        GIVEN existing rating
        WHEN user updates via PUT
        THEN values should change
        Level: EDGE CASE
        """
        authenticated_client.post(
            f"/jokes/{sample_joke}/ratings",
            json={
                "funniness": 3,
                "appropriateness": 3,
                "originality": 3
            }
        )

        res = authenticated_client.put(
            f"/jokes/{sample_joke}/ratings/me",
            json={
                "funniness": 5,
                "appropriateness": 5,
                "originality": 5
            }
        )

        assert res.status_code == 200
        assert res.get_json()["funniness"] == 5

    # ---------- ERROR CASE 1 ----------
    def test_duplicate_rating_returns_409(self, authenticated_client, sample_joke):
        """
        GIVEN existing rating
        WHEN POST again
        THEN return 409
        Level: ERROR CASE
        """
        authenticated_client.post(
            f"/jokes/{sample_joke}/ratings",
            json={
                "funniness": 3,
                "appropriateness": 3,
                "originality": 3
            }
        )

        res = authenticated_client.post(
            f"/jokes/{sample_joke}/ratings",
            json={
                "funniness": 3,
                "appropriateness": 3,
                "originality": 3
            }
        )

        assert res.status_code == 409

    # ---------- ERROR CASE 2 ----------
    def test_invalid_score_returns_400(self, authenticated_client, sample_joke):
        """
        GIVEN invalid rating (>5)
        WHEN POST request
        THEN return 400
        Level: ERROR CASE
        """
        res = authenticated_client.post(
            f"/jokes/{sample_joke}/ratings",
            json={
                "funniness": 10,
                "appropriateness": 2,
                "originality": 2
            }
        )

        assert res.status_code == 400
