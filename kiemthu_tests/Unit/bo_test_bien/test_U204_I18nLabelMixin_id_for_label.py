# U204 (I18nLabelMixin.id_for_label) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.core.files.uploadedfile import SimpleUploadedFile


from django.forms.models import ModelChoiceIteratorValue


from pretalx.common.forms.widgets import (
    EnhancedSelectMixin,
    I18nLabelMixin,
    ProfilePictureWidget,
    add_attribute,
)


from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    SpeakerFactory,
    UserFactory,
)


class _DummyI18nWidget(I18nLabelMixin):
    def __init__(self, locales, enabled_locales):
        self.locales = locales
        self.enabled_locales = enabled_locales


def _make_pic_widget(is_required=False, stored_filename=None):
    widget = ProfilePictureWidget()
    widget.is_required = is_required
    widget.stored_filename = stored_filename
    widget.__dict__["picture_options"] = {
        "current_picture": {"pk": 3, "url": "/m/3.png", "thumbnail_url": "/m/3t.png"},
        "other_pictures": [
            {"pk": 3, "url": "/m/3.png", "thumbnail_url": "/m/3t.png", "label": "E1", "is_current": True},
            {"pk": 5, "url": "/m/5.png", "thumbnail_url": "/m/5t.png", "label": "E2", "is_current": False},
        ],
    }
    return widget


@pytest.mark.parametrize('locales, enabled, id_, expected', [(['en', 'de'], ['en', 'de'], 'id_name', 'id_name_0'), (['en', 'de', 'fr'], ['fr'], 'id_name', 'id_name_2'), (['en', 'de', 'fr'], ['de'], 'id_name', 'id_name_1')], ids=['U204-BB-04', 'U204-BB-05', 'U204-BB-06'])
def test_i18n_label_id_for_label(locales, enabled, id_, expected):
    widget = _DummyI18nWidget(locales, enabled)
    assert widget.id_for_label(id_) == expected
