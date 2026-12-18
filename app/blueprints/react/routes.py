from pathlib import Path

from flask import abort, current_app, send_from_directory

from app.blueprints.react import bp


@bp.route("/", defaults={"path": ""})
@bp.route("/<path:path>")
def serve_react_app(path):
    build_directory = Path(current_app.static_folder) / "react"
    if not (build_directory / "index.html").is_file():
        abort(
            503,
            description=(
                "The React application has not been built. "
                "Run npm --prefix frontend install and npm --prefix frontend run build."
            ),
        )
    return send_from_directory(build_directory, "index.html")
