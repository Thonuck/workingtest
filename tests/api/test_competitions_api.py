from datetime import date

from app import db
from app.models import Competition, CompetitionResult


def test_list_competitions_includes_result_publication_status(client, app):
    with app.app_context():
        published = Competition(
            name="Published WT",
            level="A",
            location="Berlin",
            date=date(2026, 5, 2),
        )
        unpublished = Competition(
            name="Upcoming WT",
            level="F",
            location="Hamburg",
            date=date(2026, 6, 3),
        )
        db.session.add_all([published, unpublished])
        db.session.flush()
        db.session.add(
            CompetitionResult(competition_id=published.id, published=True)
        )
        db.session.commit()

    response = client.get("/api/v1/competitions")

    assert response.status_code == 200
    records = response.json["competitions"]
    assert {
        (record["name"], record["date"], record["results_published"])
        for record in records
    } == {
        ("Published WT", "2026-05-02", True),
        ("Upcoming WT", "2026-06-03", False),
    }


def test_get_competition_returns_details(client, app):
    with app.app_context():
        competition = Competition(
            name="Test WT",
            level="O",
            location="Munich",
            date=date(2026, 7, 4),
        )
        db.session.add(competition)
        db.session.commit()
        competition_id = competition.id

    response = client.get(f"/api/v1/competitions/{competition_id}")

    assert response.status_code == 200
    assert response.json["competition"] == {
        "id": competition_id,
        "name": "Test WT",
        "level": "O",
        "location": "Munich",
        "date": "2026-07-04",
        "results_published": False,
    }


def test_get_missing_competition_returns_json_404(client):
    response = client.get("/api/v1/competitions/999")

    assert response.status_code == 404
    assert response.json["error"]["code"] == "not_found"


def test_session_endpoint_reports_anonymous_and_logged_in_users(client):
    anonymous_response = client.get("/api/v1/session")

    assert anonymous_response.status_code == 200
    assert anonymous_response.json == {
        "authenticated": False,
        "user": None,
    }

    client.post(
        "/users/login",
        data={"username": "testuser", "password": "secret"},
    )
    authenticated_response = client.get("/api/v1/session")

    assert authenticated_response.status_code == 200
    assert authenticated_response.json["authenticated"] is True
    assert authenticated_response.json["user"]["username"] == "testuser"
    assert authenticated_response.json["user"]["role"] == "guest"
