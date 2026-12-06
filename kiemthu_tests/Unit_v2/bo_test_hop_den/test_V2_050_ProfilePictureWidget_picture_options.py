"""V2-050 (ProfilePictureWidget.picture_options) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [self] → event_count của từng ảnh
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): current_picture, user / upload_only, avatar rỗng
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.forms import widgets as widgets_mod
from pretalx.common.forms.widgets import ProfilePictureWidget


class _DummyQuerySet:
    def __init__(self, items):
        self._items = list(items)

    def filter(self, *args, **kwargs):
        if kwargs.get("avatar__gt") == "":
            return _DummyQuerySet([p for p in self._items if p.has_avatar])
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


def _stub_pictures(monkeypatch, pictures):
    monkeypatch.setattr(widgets_mod.ProfilePicture, "objects", _DummyQuerySet(pictures))


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_050_BB_01():
    widget = ProfilePictureWidget(user=None, current_picture=None)
    assert widget.picture_options == {"current_picture": None, "other_pictures": []}


def test_V2_050_BB_02(monkeypatch):
    user = SimpleNamespace(pk=1)
    current = _make_picture(3, "", has_avatar=False)
    pic = _make_picture(5, "/m/b.png", thumb_url="/m/b_t.png", has_avatar=True, event_count=0)
    _stub_pictures(monkeypatch, [current, pic])

    widget = ProfilePictureWidget(user=user, current_picture=current, upload_only=False)
    opts = widget.picture_options

    assert opts["current_picture"] is None
    assert len(opts["other_pictures"]) == 1
    assert opts["other_pictures"][0]["pk"] == pic.pk
    assert opts["other_pictures"][0]["label"] == ""
    assert opts["other_pictures"][0]["is_current"] is False


def test_V2_050_BB_03(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic = _make_picture(
        3,
        "/m/a.png",
        thumb_url="/m/a_t.png",
        has_avatar=True,
        event_count=1,
        speakers=[SimpleNamespace(event=SimpleNamespace(name="PyCon"))],
    )
    _stub_pictures(monkeypatch, [pic])

    widget = ProfilePictureWidget(user=user, current_picture=pic)
    opts = widget.picture_options

    assert opts["current_picture"]["pk"] == pic.pk
    assert opts["current_picture"]["thumbnail_url"] == "/m/a_t.png"
    assert opts["other_pictures"][0]["label"] == "PyCon"
    assert opts["other_pictures"][0]["is_current"] is True


def test_V2_050_BB_04(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic1 = _make_picture(3, "/m/a.png", thumb_url=None, has_avatar=True)
    pic2 = _make_picture(5, "/m/b.png", thumb_url=None, has_avatar=True)
    _stub_pictures(monkeypatch, [pic1, pic2])

    widget = ProfilePictureWidget(user=user, current_picture=pic1, upload_only=True)
    opts = widget.picture_options

    assert opts["current_picture"]["thumbnail_url"] == pic1.avatar.url
    assert opts["other_pictures"] == []


# NGHI LỖI: is_current trả None thay vì False khi current_picture=None
def test_V2_050_BB_05(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic = _make_picture(
        3,
        "/m/a.png",
        has_avatar=True,
        event_count=2,
        speakers=[
            SimpleNamespace(event=SimpleNamespace(name="E1")),
            SimpleNamespace(event=SimpleNamespace(name="E2")),
        ],
    )
    _stub_pictures(monkeypatch, [pic])

    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options

    assert opts["other_pictures"][0]["label"] == "2 events"
    assert opts["other_pictures"][0]["is_current"] is False


def test_V2_050_BB_06(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic_a = _make_picture(3, "", has_avatar=False)
    pic_b = _make_picture(5, "/m/b.png", has_avatar=True)
    _stub_pictures(monkeypatch, [pic_a, pic_b])

    widget = ProfilePictureWidget(user=user, current_picture=None)
    opts = widget.picture_options

    assert [p["pk"] for p in opts["other_pictures"]] == [pic_b.pk]


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_050_BB_07(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic = _make_picture(5, "/m/b.png", has_avatar=True, event_count=0)
    _stub_pictures(monkeypatch, [pic])

    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == ""


def test_V2_050_BB_08(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic = _make_picture(
        3,
        "/m/a.png",
        has_avatar=True,
        event_count=1,
        speakers=[SimpleNamespace(event=SimpleNamespace(name="PyCon"))],
    )
    _stub_pictures(monkeypatch, [pic])

    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "PyCon"


def test_V2_050_BB_09(monkeypatch):
    user = SimpleNamespace(pk=1)
    pic = _make_picture(
        3,
        "/m/a.png",
        has_avatar=True,
        event_count=2,
        speakers=[
            SimpleNamespace(event=SimpleNamespace(name="E1")),
            SimpleNamespace(event=SimpleNamespace(name="E2")),
        ],
    )
    _stub_pictures(monkeypatch, [pic])

    widget = ProfilePictureWidget(user=user, current_picture=None)
    assert widget.picture_options["other_pictures"][0]["label"] == "2 events"
