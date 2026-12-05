"""V2-050 (ProfilePictureWidget.picture_options) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [self] → event_count của từng ảnh
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): current_picture, user / upload_only, avatar rỗng
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

def test_U071_BB_01():
    widget = ProfilePictureWidget(user=None, current_picture=None)
    assert widget.picture_options == {"current_picture": None, "other_pictures": []}

@pytest.mark.django_db
def test_U071_BB_02():
    user = UserFactory()
    current = ProfilePictureFactory(user=user, avatar="")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=current, upload_only=False)
    opts = widget.picture_options
    assert opts["current_picture"] is None
    assert len(opts["other_pictures"]) == 1
    assert opts["other_pictures"][0]["pk"] == pic.pk
    assert opts["other_pictures"][0]["label"] == ""
    assert opts["other_pictures"][0]["is_current"] is False

@pytest.mark.django_db
def test_U071_BB_03(mocker):
    user = UserFactory()
    event = EventFactory(name="PyCon")
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=event, profile_picture=pic)
    mocker.patch.object(type(pic), "get_avatar_url", return_value="/m/a_t.png")
    widget = ProfilePictureWidget(user=user, current_picture=pic)
    opts = widget.picture_options
    assert opts["current_picture"]["pk"] == pic.pk
    assert opts["current_picture"]["thumbnail_url"] == "/m/a_t.png"
    assert opts["other_pictures"][0]["label"] == "PyCon"
    assert opts["other_pictures"][0]["is_current"] is True

@pytest.mark.django_db
def test_U071_BB_04(mocker):
    user = UserFactory()
    pic1 = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    mocker.patch.object(type(pic1), "get_avatar_url", return_value=None)
    widget = ProfilePictureWidget(user=user, current_picture=pic1, upload_only=True)
    opts = widget.picture_options
    assert opts["current_picture"]["thumbnail_url"] == pic1.avatar.url
    assert opts["other_pictures"] == []

@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: is_current trả None thay vì False khi current_picture=None",
    strict=True,
)
def test_U071_BB_05():
    user = UserFactory()
    e1, e2 = EventFactory(), EventFactory()
    pic = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("a.png", b"img"))
    SpeakerFactory(user=user, event=e1, profile_picture=pic)
    SpeakerFactory(user=user, event=e2, profile_picture=pic)
    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options
    assert opts["other_pictures"][0]["label"] == "2 events"
    assert opts["other_pictures"][0]["is_current"] is False

@pytest.mark.django_db
def test_U071_BB_06():
    user = UserFactory()
    ProfilePictureFactory(user=user, avatar="")
    pic_b = ProfilePictureFactory(user=user, avatar=SimpleUploadedFile("b.png", b"img"))
    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options
    assert [p["pk"] for p in opts["other_pictures"]] == [pic_b.pk]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
