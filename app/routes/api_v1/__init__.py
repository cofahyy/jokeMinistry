from flask import Blueprint, jsonify, request

api_v1_bp = Blueprint("api_v1", __name__, url_prefix="/api/v1")


@api_v1_bp.app_errorhandler(404)
def api_not_found(error):
    if request.path.startswith("/api/v1"):
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "The requested resource does not exist."
            }
        }), 404
    return error


@api_v1_bp.app_errorhandler(405)
def api_method_not_allowed(error):
    if request.path.startswith("/api/v1"):
        return jsonify({
            "error": {
                "code": "METHOD_NOT_ALLOWED",
                "message": "This HTTP method is not supported for this endpoint."
            }
        }), 405
    return error


from . import jokes  # noqa: E402, F401
