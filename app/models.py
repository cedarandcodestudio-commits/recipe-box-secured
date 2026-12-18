"""Users and recipes, as ORM model classes. All data access goes through these."""

from .extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.Text, nullable=False, unique=True)
    password_hash = db.Column(db.Text, nullable=False)
    role = db.Column(db.Text, nullable=False, default="user")
<<<<<<< HEAD
    favorites = db.relationship("Favorite", back_populates="user", cascade="all, delete-orphan")
    recipes = db.relationship("Recipe", back_populates="owner")

    def to_dict(self):
        # Never include password_hash in a response.
        return {"id": self.id, "username": self.username, "role": self.role}
=======
    recipes = db.relationship("Recipe", back_populates="user")
>>>>>>> 906d70b3555243beea8385fff33162a1eec8790c

    def __repr__(self):
        return f"<User {self.id} {self.username}>"


class Recipe(db.Model):
    __tablename__ = "recipes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.Text, nullable=False, unique=True)
    ingredients = db.Column(db.Text, nullable=False)
    instructions = db.Column(db.Text, nullable=False, default="")
    is_public = db.Column(db.Integer, nullable=False, default=1)
<<<<<<< HEAD
    servings = db.Column(db.Integer)  # added in Lesson 6 (optional)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    favorites = db.relationship("Favorite", back_populates="recipe", cascade="all, delete-orphan")
    owner = db.relationship("User", back_populates="recipes")
=======
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    prep_time = db.Column(db.Integer)

    user = db.relationship("User", back_populates="recipes")
>>>>>>> 906d70b3555243beea8385fff33162a1eec8790c

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "ingredients": self.ingredients,
            "instructions": self.instructions,
            "is_public": bool(self.is_public),
            "servings": self.servings,
            "user_id": self.user_id,
            "prep_time": self.prep_time,
        }

    def __repr__(self):
        return f"<Recipe {self.id} {self.title}>"
class Favorite(db.Model):
    __tablename__ = "favorites"
    __table_args__ = (
        db.UniqueConstraint("user_id", "recipe_id", name="uq_favorites_user_recipe"),
    )

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    recipe_id = db.Column(db.Integer, db.ForeignKey("recipes.id"), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    user = db.relationship("User", back_populates="favorites")
    recipe = db.relationship("Recipe", back_populates="favorites")

<<<<<<< HEAD
    def __repr__(self):
        return f"<Favorite user={self.user_id} recipe={self.recipe_id}>"
=======

class DuplicateError(Exception):
    """A UNIQUE column (username, recipe title) already holds this value."""


def recipe_to_dict(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "ingredients": row["ingredients"],
        "instructions": row["instructions"],
        "is_public": bool(row["is_public"]),
        "user_id": row["user_id"],
    }


def user_to_dict(row):
    # Never include password_hash in a response.
    return {"id": row["id"], "username": row["username"], "role": row["role"]}


# --- recipes --------------------------------------------------------------------


def find_recipe(recipe_id):
    # Used by the write paths (create, update, delete), which Lesson 3 ports.
    return get_db().execute(
        "SELECT * FROM recipes WHERE id = ?", (recipe_id,)
    ).fetchone()



# --- users ----------------------------------------------------------------------


def all_users():
    return get_db().execute("SELECT * FROM users ORDER BY id").fetchall()


def find_user(user_id):
    return get_db().execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def find_user_by_username(username):
    return get_db().execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()


def insert_user(username, password_hash):
    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, 'user')",
            (username, password_hash),
        )
        db.commit()
    except sqlite3.IntegrityError:
        raise DuplicateError()
    return cur.lastrowid
>>>>>>> 906d70b3555243beea8385fff33162a1eec8790c
