from flask import Blueprint, g, jsonify

from ..extensions import limiter
from ..middleware import login_required
from ..services import favorite_service

favorites_bp = Blueprint("favorites", __name__)


@favorites_bp.post("/recipes/<int:recipe_id>/favorite")
@limiter.limit("10 per minute")
@login_required
def favorite_recipe(recipe_id):
    recipe, created = favorite_service.favorite_recipe(g.current_user, recipe_id)
    return jsonify(recipe), 201 if created else 200


@favorites_bp.delete("/recipes/<int:recipe_id>/favorite")
@limiter.limit("10 per minute")
@login_required
def unfavorite_recipe(recipe_id):
    favorite_service.unfavorite_recipe(g.current_user, recipe_id)
    return "", 204


@favorites_bp.get("/me/favorites")
@login_required
def list_favorites():
    return jsonify(favorite_service.list_favorites(g.current_user))