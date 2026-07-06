from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user

from app.extensions import db
from app.models import Rating, Joke

ratings_bp = Blueprint("ratings", __name__)


def validate(data):
    for field in ["funniness", "appropriateness", "originality"]:
        if field not in data:
            return f"{field} required"
        if not isinstance(data[field], int):
            return f"{field} must be int"
        if data[field] < 1 or data[field] > 5:
            return f"{field} must be 1–5"
    return None


@ratings_bp.route("/jokes/<int:joke_id>/ratings", methods=["POST"])
@login_required
def create_rating(joke_id):

    joke = Joke.query.get(joke_id)
    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found"
            }
        }), 404

    data = request.get_json() or {}
    err = validate(data)
    if err:
        return jsonify({
            "error": {
                "code": "BAD_REQUEST",
                "message": err
            }
        }), 400

    existing = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if existing:
        return jsonify({
            "error": {
                "code": "CONFLICT",
                "message": "Already rated"
            }
        }), 409

    rating = Rating(
        user_id=current_user.id,
        joke_id=joke_id,
        funniness=data["funniness"],
        appropriateness=data["appropriateness"],
        originality=data["originality"]
    )

    db.session.add(rating)
    db.session.commit()

    current_app.logger.info(
        "Rating created",
        extra={
            "event": "rating_created",
            "user_id": current_user.id,
            "joke_id": joke_id,
            "funniness": rating.funniness,
            "appropriateness": rating.appropriateness,
            "originality": rating.originality,
            "endpoint": f"POST /jokes/{joke_id}/ratings",
            "status_code": 201
        }
    )

    return jsonify({
        "id": rating.id,
        "joke_id": joke_id,
        "funniness": rating.funniness,
        "appropriateness": rating.appropriateness,
        "originality": rating.originality
    }), 201


@ratings_bp.route("/jokes/<int:joke_id>/ratings/me", methods=["GET"])
@login_required
def get_my_rating(joke_id):

    rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if not rating:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Not found"
            }
        }), 404

    return jsonify({
        "id": rating.id,
        "joke_id": joke_id,
        "funniness": rating.funniness,
        "appropriateness": rating.appropriateness,
        "originality": rating.originality
    }), 200


@ratings_bp.route("/jokes/<int:joke_id>/ratings/me", methods=["PUT"])
@login_required
def update_my_rating(joke_id):

    rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if not rating:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Not found"
            }
        }), 404

    data = request.get_json() or {}
    err = validate(data)
    if err:
        return jsonify({
            "error": {
                "code": "BAD_REQUEST",
                "message": err
            }
        }), 400

    rating.funniness = data["funniness"]
    rating.appropriateness = data["appropriateness"]
    rating.originality = data["originality"]

    db.session.commit()

    return jsonify({
        "id": rating.id,
        "joke_id": joke_id,
        "funniness": rating.funniness,
        "appropriateness": rating.appropriateness,
        "originality": rating.originality
    }), 200
