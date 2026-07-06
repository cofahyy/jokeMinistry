from flask import Blueprint, jsonify, request, current_app

jokes_bp = Blueprint('jokes', __name__)

_jokes = []
_next_id = 1

MAX_LENGTH = 500


@jokes_bp.route('/jokes', methods=['GET'])
def get_jokes():
    return jsonify({"data": {"jokes": _jokes}, "status": "ok"}), 200


@jokes_bp.route('/jokes', methods=['POST'])
def post_joke():
    global _next_id
    body = request.get_json(silent=True)
    text = body.get('text', '') if body else ''

    if not text or not text.strip():
        return jsonify(
            {
                "status": "error",
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "The 'text' field is required and cannot be empty.",
                },
            }
        ), 400

    if len(text) > MAX_LENGTH:
        return jsonify(
            {
                "status": "error",
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": f"Text must not exceed {MAX_LENGTH} characters.",
                },
            }
        ), 400

    joke = {"id": _next_id, "text": text}
    _next_id += 1
    _jokes.append(joke)

    current_app.logger.info(
        "Joke created",
        extra={
            "event": "joke_created",
            "joke_id": _next_id,
            "endpoint": "POST /jokes",
            "status_code": 201
        }
    )

    return jsonify({"status": "created", "data": joke}), 201
