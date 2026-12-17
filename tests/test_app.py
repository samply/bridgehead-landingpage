import re
import sys
from importlib import import_module

import pytest

from app import available_projects, create_app

BASE_ENV = {"SITE_NAME": "Teststandort", "HOST": "bridgehead.example.org", "ENVIRONMENT": "production"}


@pytest.fixture
def make_client(monkeypatch):
    def make(project, **overrides):
        for key, value in {**BASE_ENV, "PROJECT": project, **overrides}.items():
            monkeypatch.setenv(key, value)
        # Project modules may read ENVIRONMENT at import time, so import them fresh
        sys.modules.pop(f"projects.{project.lower()}", None)
        return create_app().test_client()
    return make


@pytest.mark.parametrize("project_id", available_projects())
@pytest.mark.parametrize("environment", ["production", "test"])
def test_every_project_renders(make_client, project_id, environment):
    client = make_client(project_id, ENVIRONMENT=environment)
    response = client.get("/")
    html = response.get_data(as_text=True)
    project = import_module(f"projects.{project_id}")

    assert response.status_code == 200
    assert project.projectname_friendly in html
    for service in project.services:
        assert service.name in html
    assert "<THISHOST>" not in html

    # Every referenced local asset must actually be served, e.g. no broken logo
    for path in re.findall(r'(?:src|href)="(/static/[^"]+)"', html):
        assert client.get(path).status_code == 200, path

    contact = getattr(project, "contact", None)
    if contact:
        assert f"mailto:{contact.email}" in html
    else:
        assert "No contact information provided." in html


def test_project_name_is_case_insensitive(make_client):
    html = make_client("CCP").get("/").get_data(as_text=True)
    assert 'src="/static/ccp.svg"' in html
    assert "mailto:support-ccp@dkfz-heidelberg.de" in html


def test_no_external_assets(make_client):
    html = make_client("ccp").get("/").get_data(as_text=True)
    assert not re.search(r'<(?:script|link)[^>]+(?:src|href)="https?://', html)


def test_test_environment_is_marked(make_client):
    assert "<h3>Test</h3>" not in make_client("ccp").get("/").get_data(as_text=True)
    assert "<h3>Test</h3>" in make_client("ccp", ENVIRONMENT="test").get("/").get_data(as_text=True)


@pytest.mark.parametrize("environment,expected,unexpected", [
    ("production", "https://samplelocator.bbmri.de", "samplelocator.test.bbmri.de"),
    ("test", "https://samplelocator.test.bbmri.de", "https://samplelocator.bbmri.de"),
])
def test_bbmri_links_follow_environment(make_client, environment, expected, unexpected):
    html = make_client("bbmri", ENVIRONMENT=environment).get("/").get_data(as_text=True)
    assert expected in html
    assert unexpected not in html


def test_health(make_client):
    response = make_client("minimal").get("/health")
    assert response.status_code == 200


def test_unknown_project_lists_available(make_client):
    with pytest.raises(RuntimeError, match=r"Unknown PROJECT 'foo'.*ccp"):
        make_client("foo")


def test_missing_variables(monkeypatch):
    for var in ["PROJECT", "SITE_NAME", "HOST", "ENVIRONMENT"]:
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("PROJECT", "ccp")
    with pytest.raises(RuntimeError, match="SITE_NAME, HOST, ENVIRONMENT"):
        create_app()
