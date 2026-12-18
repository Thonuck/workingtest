from flask import jsonify
from flask_login import current_user

from app.blueprints.api import bp
from app.models import Competition, CompetitionResult
from app import db


def _competition_data(competition, results_published):
    return {
        "id": competition.id,
        "name": competition.name,
        "level": competition.level,
        "location": competition.location,
        "date": competition.date.isoformat() if competition.date else None,
        "results_published": bool(results_published),
    }


@bp.get("/session")
def session_status():
    user = current_user
    authenticated = user.is_authenticated
    return jsonify({
        "authenticated": authenticated,
        "user": (
            {"id": user.id, "username": user.username, "role": user.role}
            if authenticated else None
        ),
    })


@bp.get("/competitions")
def list_competitions():
    competitions = (
        db.session.query(Competition, CompetitionResult.published)
        .outerjoin(
            CompetitionResult,
            CompetitionResult.competition_id == Competition.id,
        )
        .all()
    )
    return jsonify({
        "competitions": [
            _competition_data(competition, published)
            for competition, published in competitions
        ]
    })


@bp.get("/competitions/<int:competition_id>")
def get_competition(competition_id):
    competition = db.session.get(Competition, competition_id)
    if competition is None:
        return jsonify({
            "error": {
                "code": "not_found",
                "message": "Competition not found.",
            }
        }), 404

    result_status = db.session.query(CompetitionResult.published).filter_by(
        competition_id=competition_id
    ).scalar()
    return jsonify({
        "competition": _competition_data(competition, result_status)
    })
