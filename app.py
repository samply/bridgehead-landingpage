from importlib import import_module
from os import environ
from pathlib import Path

from flask import Flask, render_template, url_for

from common import ServiceType

REQUIRED_VARS = ["PROJECT", "SITE_NAME", "HOST", "ENVIRONMENT"]
BASE_DIR = Path(__file__).resolve().parent


def available_projects():
    return sorted(path.stem for path in (BASE_DIR / "projects").glob("*.py"))


def load_config():
    missing_vars = [var for var in REQUIRED_VARS if not environ.get(var)]
    if missing_vars:
        raise RuntimeError(f"Please define variables: {', '.join(missing_vars)}")

    config = {var: environ[var] for var in REQUIRED_VARS}
    # Normalize once so the module import, logo lookup and template all agree
    config["PROJECT"] = config["PROJECT"].lower()
    if config["PROJECT"] not in available_projects():
        raise RuntimeError(f"Unknown PROJECT '{environ['PROJECT']}'. "
                           f"Available projects: {', '.join(available_projects())}")
    return config


def create_app():
    config = load_config()
    project_id = config["PROJECT"]
    project = import_module(f"projects.{project_id}")

    app = Flask(__name__)

    has_logo = (BASE_DIR / "static" / f"{project_id}.svg").is_file()
    if not has_logo:
        app.logger.warning("No logo found at static/%s.svg", project_id)

    @app.route("/")
    def page():
        return render_template("page.template",
                               site_name=config["SITE_NAME"],
                               production=config["ENVIRONMENT"] == "production",
                               thishostname=config["HOST"],
                               projectname=project.projectname_friendly,
                               logo=url_for("static", filename=f"{project_id}.svg") if has_logo else None,
                               contact=getattr(project, "contact", None),
                               centralservices=[service for service in project.services if
                                                service.type == ServiceType.CENTRAL],
                               localservices=[service for service in project.services if
                                              service.type == ServiceType.BRIDGEHEAD])

    @app.route("/health")
    def health():
        return "OK"

    return app


if __name__ == '__main__':
    create_app().run()
