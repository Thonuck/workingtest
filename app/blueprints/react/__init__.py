from flask import Blueprint

bp = Blueprint("react", __name__, url_prefix="/react")

from app.blueprints.react import routes
