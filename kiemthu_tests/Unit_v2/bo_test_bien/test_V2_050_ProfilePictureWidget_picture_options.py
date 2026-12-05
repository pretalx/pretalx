"""V2-050 (ProfilePictureWidget.picture_options) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Input [self] → event_count của từng ảnh (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U071 (ProfilePictureWidget.picture_options) — Bộ test Biên & Cận biên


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


@pytest.mark.django_db
def test_U071_BB_07():
    user = UserFactory()
    ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == ""


@pytest.mark.django_db
def test_U071_BB_08():
    user = UserFactory()
    event = EventFactory(name="PyCon")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=event, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "PyCon"


@pytest.mark.django_db
def test_U071_BB_09():
    user = UserFactory()
    e1, e2 = EventFactory(), EventFactory()
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=e1, profile_picture=pic)
    SpeakerFactory(user=user, event=e2, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "2 events"
