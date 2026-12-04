import tempfile
import uuid
from pathlib import Path

import pytest
from django.apps import apps
from django.conf import settings
from django.contrib.contenttypes.models import ContentType
from django.core.cache import caches
from django.test import override_settings
from django.utils import timezone, translation
from django_scopes import scopes_disabled
from hierarkey.proxy import dirty_cache_keys

from pretalx.agenda.views import widget as widget_module


@pytest.fixture
def sample_text():
    return "abc"


@pytest.hookimpl(hookwrapper=True)
def pytest_fixture_setup(fixturedef, request):
    with scopes_disabled():
        yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    with scopes_disabled():
        yield


@pytest.fixture(autouse=True)
def _instance_identifier(monkeypatch):
    monkeypatch.setattr(
        "pretalx.common.models.settings.INSTANCE_IDENTIFIER",
        uuid.UUID("8d0ff8b1-a29a-4b06-bc66-77b1d0aeeb31"),
    )


@pytest.fixture(autouse=True)
def reset_hierarkey_cache_state():
    dirty_cache_keys.set(set())


@pytest.fixture(autouse=True)
def _clear_caches():
    yield
    for alias in settings.CACHES:
        caches[alias].clear()


@pytest.fixture(autouse=True)
def _reset_translation_state():
    previous_language = translation.get_language()
    yield
    translation.activate(previous_language)
    timezone.deactivate()


@pytest.fixture(autouse=True, scope="session")
def _stub_widget_js():
    with tempfile.TemporaryDirectory() as tmp_dir:
        widget_file = Path(tmp_dir) / "agenda/js/pretalx-schedule.min.js"
        widget_file.parent.mkdir(parents=True, exist_ok=True)
        widget_file.write_text("/* test stub for pretalx-schedule.min.js */\n")
        with override_settings(STATICFILES_DIRS=[tmp_dir, *settings.STATICFILES_DIRS]):
            widget_module.WIDGET_JS_CHECKSUM = None
            widget_module.WIDGET_JS_CONTENT = None
            yield


@pytest.fixture(autouse=True)
def _warm_content_types(request):
    if request.node.get_closest_marker("django_db"):
        request.getfixturevalue("db")
        ContentType.objects.get_for_models(*apps.get_models())
