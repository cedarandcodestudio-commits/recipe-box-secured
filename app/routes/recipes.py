from time import time

from flask import Blueprint, current_app, g, jsonify, request
from urllib.parse import quote
import asyncio
import httpx
from ..extensions import cache, db
from ..models import Recipe
from ..middleware import login_required
from ..services import recipe_service


recipes_bp = Blueprint("recipes", __name__)

@recipes_bp.get("")
@cache.cached(timeout=10)
def list_recipes():
    return jsonify(recipe_service.list_recipes(g.current_user))


@recipes_bp.get("/stats")
@cache.cached(timeout=60, key_prefix="recipe_stats")
def recipe_stats():
    # Cached for 60 seconds: public data only, so one cached copy serves everyone.
    return jsonify(recipe_service.recipe_stats())


@recipes_bp.get("/<int:recipe_id>")
@cache.cached(timeout=10)
def get_recipe(recipe_id):
    return jsonify(recipe_service.get_recipe(recipe_id, g.current_user))


@recipes_bp.post("")
@login_required
def create_recipe():
    recipe = recipe_service.create_recipe(request.get_json(silent=True), g.current_user)
    cache.delete("recipe_stats")
    return jsonify(recipe), 201


@recipes_bp.patch("/<int:recipe_id>")
@login_required
def update_recipe(recipe_id):
    data = request.get_json(silent=True)
    recipe = recipe_service.update_recipe(recipe_id, data, g.current_user)
    cache.delete("recipe_stats")
    return jsonify(recipe)


@recipes_bp.delete("/<int:recipe_id>")
@login_required
def delete_recipe(recipe_id):
    recipe_service.delete_recipe(recipe_id, g.current_user)
    cache.delete("recipe_stats")
    return "", 204

@recipes_bp.get("/slow-async")
async def slow_async():
    first_recipe = db.session.scalars(db.select(Recipe)).first()  # blocking
    base_url = current_app.config["SLOW_SERVICE_URL"]
    ingredients = ["milk", "rice", "flour"]
    urls = [f"{base_url}/nutrition/{ingredient}" for ingredient in ingredients]

    async with httpx.AsyncClient() as client:
        coros = [client.get(url) for url in urls]
        responses = await asyncio.gather(*coros)

    return {
        "first_recipe": first_recipe.title if first_recipe else None,
        "statuses": [response.status_code for response in responses],
    }
NUTRITION_TIMEOUT = 2  # seconds per ingredient


async def fetch_nutrition(client, base_url, ingredient):
    url = f"{base_url}/nutrition/{quote(ingredient, safe='')}"
    try:
        response = await asyncio.wait_for(client.get(url), timeout=NUTRITION_TIMEOUT)
        response.raise_for_status()
        return {"ingredient": ingredient, "status": "ok", "nutrition": response.json()}
    except (TimeoutError, httpx.HTTPError):
               return {"ingredient": ingredient, "status": "fallback", "nutrition": None}

@recipes_bp.get("/<int:recipe_id>/nutrition")
async def recipe_nutrition(recipe_id):
    recipe = recipe_service.get_recipe(recipe_id, g.current_user)
    ingredients = [i.strip() for i in recipe["ingredients"].split(",") if i.strip()]
    base_url = current_app.config["SLOW_SERVICE_URL"]

    async with httpx.AsyncClient() as client:
        # All ingredients at the same time
        results = await asyncio.gather(
            *[fetch_nutrition(client, base_url, i) for i in ingredients]
        )

    return {"recipe": recipe["title"], "results": results}

@recipes_bp.get("/<int:recipe_id>/nutrition-seq")
async def recipe_nutrition_seq(recipe_id):
    recipe = recipe_service.get_recipe(recipe_id, g.current_user)
    ingredients = [i.strip() for i in recipe["ingredients"].split(",") if i.strip()]
    base_url = current_app.config["SLOW_SERVICE_URL"]
    async with httpx.AsyncClient() as client:
        results = [await fetch_nutrition(client, base_url, i) for i in ingredients]
    return {"recipe": recipe["title"], "results": results}