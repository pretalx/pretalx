# U204 (I18nLabelMixin.id_for_label) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    ("locales", "enabled_locales", "id_", "expected"),
    (
        ([], {"en"}, "id_title", ""),
        (["de", "fr"], {"en"}, "id_title", ""),
        (["de", "en"], {"en"}, "", ""),
        (["de", "en"], {"en"}, "id_title", "id_title_1"),
    ),
)
def test_i18n_label_mixin_id_for_label(locales, enabled_locales, id_, expected):
    mixin = widgets_mod.I18nLabelMixin()
    mixin.locales = locales
    mixin.enabled_locales = enabled_locales

    assert mixin.id_for_label(id_) == expected
