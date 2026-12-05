# U271 (add_attribute) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.forms.models import ModelChoiceIteratorValue
from pretalx.common.forms import widgets as widgets_mod


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items):
        self._items = items

    def filter(self, *args, **kwargs):
        return self

    def annotate(self, *args, **kwargs):
        return self

    def select_related(self, *args, **kwargs):
        return self

    def prefetch_related(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        return self._items

def _make_picture(pk, url, thumb_url=None, has_avatar=True, event_count=0, speakers=()):
    return SimpleNamespace(
        pk=pk,
        has_avatar=has_avatar,
        avatar=SimpleNamespace(url=url),
        get_avatar_url=lambda thumbnail="default": thumb_url,
        event_count=event_count,
        speakers=SimpleNamespace(all=lambda: list(speakers)),
    )


def test_add_attribute_creates_dict_and_handles_missing_none_and_existing():
    assert widgets_mod.add_attribute(None, "class", "new-cls") == {"class": "new-cls"}
    assert widgets_mod.add_attribute({"class": None}, "class", "new-cls") == {
        "class": "new-cls"
    }
    assert widgets_mod.add_attribute({"class": "  base  "}, "class", "extra") == {
        "class": "base extra"
    }
