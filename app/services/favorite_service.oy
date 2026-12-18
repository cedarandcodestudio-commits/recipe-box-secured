"""Business rules for favorites: who may favorite what, and listing them."""
from sqlalchemy.exc import IntegrityError

from ..extensions import db
from ..models import Favorite, Recipe
from . import ServiceError


def _can_see(user, recipe):
    return bool(recipe.is_public) or recipe.user_id == user["id"] or user["role"] == "admin"


def _find(user, recipe_id):
    return db.session.scalar(
        db.select(Favorite).filter_by(user_id=user["id"], recipe_id=recipe_id)
    )


def favorite_recipe(user, recipe_id):
    """Returns (recipe_dict, created). created is False if it was already a favorite."""
    recipe = db.session.get(Recipe, recipe_id)
    if recipe is None:
        raise ServiceError("recipe not found", 404)
    if not _can_see(user, recipe):
        raise ServiceError("this recipe is private", 403)
    if _find(user, recipe_id):
        return recipe.to_dict(), False
    db.session.add(Favorite(user_id=user["id"], recipe_id=recipe_id))
    try:
        db.session.commit()
    except IntegrityError:  # two requests at once: the unique constraint caught it
        db.session.rollback()
        return recipe.to_dict(), False
    return recipe.to_dict(), True


def unfavorite_recipe(user, recipe_id):
    favorite = _find(user, recipe_id)
    if favorite is None:
        raise ServiceError("that recipe is not in your favorites", 404)
    db.session.delete(favorite)
    db.session.commit()


def list_favorites(user):
    """The user's favorited recipes, newest favorite first, hiding any they can no longer see."""
    query = (
        db.select(Recipe)
        .join(Favorite, Favorite.recipe_id == Recipe.id)
        .where(Favorite.user_id == user["id"])
        .order_by(Favorite.created_at.desc(), Favorite.id.desc())
    )
    return [recipe.to_dict() for recipe in db.session.scalars(query) if _can_see(user, recipe)]