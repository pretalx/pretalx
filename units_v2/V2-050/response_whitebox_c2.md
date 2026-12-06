# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-050` (`ProfilePictureWidget.picture_options`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_050_ProfilePictureWidget_picture_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-050-WB-01 | `START → 1 → 2 → 3 → 12 → EXIT ; START → 1 → 3 → 12 → EXIT` | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) |
| P2 | V2-050-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 11 → 5 → 12 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 11 → 5 → 12 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 8 → 10 → 11 → 5 → 12 → EXIT` | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-050-WB-01 | P1 | `test_profile_picture_widget_picture_options_without_user_or_upload_only` | no_avatar = _make_picture(1, '/a.webp', has_avatar=False); widget = widgets_mod.ProfilePictureWidget(user=None, current_picture=no_avatar, upload_on…; current = _make_picture(2, '/b.webp', thumb_url=None, has_avatar=Tru… | assert widget.picture_options == {'current_picture': None, 'other_pictures': []}; assert widget_upload_only.picture_options == {'current_picture': {'pk': 2, 'url': '/b.webp', 'thumbnail_url':… | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) | Pass |
| V2-050-WB-02 | P2 | `test_profile_picture_widget_picture_options_lists_other_pictures` | pic_current = _make_picture(1, '/1.webp', thumb_url='/1-thumb.webp', event_count=1, speak…; pic_one_no_speaker = _make_picture(2, '/2.webp', thumb_url=None, event_count=1, speakers=…; pic_multi = _make_picture(3, '/3.we… | assert options['current_picture'] == {'pk': 1, 'url': '/1.webp', 'thumbnail_url': '/1-thumb.webp'}; assert options['other_pictures'] == [{'pk': 1, 'url': '/1.webp', 'thumbnail_url': '/1-thumb.webp', 'label': '… | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_050_ProfilePictureWidget_picture_options.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_050_ProfilePictureWidget_picture_options.py
# U071 (ProfilePictureWidget.picture_options) — Bộ test Hộp trắng (C2)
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


def test_profile_picture_widget_picture_options_without_user_or_upload_only():
    no_avatar = _make_picture(1, "/a.webp", has_avatar=False)
    widget = widgets_mod.ProfilePictureWidget(
        user=None, current_picture=no_avatar, upload_only=False
    )
    assert widget.picture_options == {"current_picture": None, "other_pictures": []}

    current = _make_picture(2, "/b.webp", thumb_url=None, has_avatar=True)
    widget_upload_only = widgets_mod.ProfilePictureWidget(
        user=SimpleNamespace(pk=1), current_picture=current, upload_only=True
    )
    assert widget_upload_only.picture_options == {
        "current_picture": {"pk": 2, "url": "/b.webp", "thumbnail_url": "/b.webp"},
        "other_pictures": [],
    }


def test_profile_picture_widget_picture_options_lists_other_pictures(monkeypatch):
    pic_current = _make_picture(
        1,
        "/1.webp",
        thumb_url="/1-thumb.webp",
        event_count=1,
        speakers=[SimpleNamespace(event=SimpleNamespace(name="Conf A"))],
    )
    pic_one_no_speaker = _make_picture(
        2, "/2.webp", thumb_url=None, event_count=1, speakers=[]
    )
    pic_multi = _make_picture(3, "/3.webp", thumb_url="/3-thumb.webp", event_count=3)
    pic_zero = _make_picture(4, "/4.webp", thumb_url="/4-thumb.webp", event_count=0)

    monkeypatch.setattr(
        widgets_mod.ProfilePicture,
        "objects",
        _DummyQuerySet([pic_current, pic_one_no_speaker, pic_multi, pic_zero]),
    )

    widget = widgets_mod.ProfilePictureWidget(
        user=SimpleNamespace(pk=10), current_picture=pic_current, upload_only=False
    )
    options = widget.picture_options

    assert options["current_picture"] == {
        "pk": 1,
        "url": "/1.webp",
        "thumbnail_url": "/1-thumb.webp",
    }
    assert options["other_pictures"] == [
        {
            "pk": 1,
            "url": "/1.webp",
            "thumbnail_url": "/1-thumb.webp",
            "label": "Conf A",
            "is_current": True,
        },
        {
            "pk": 2,
            "url": "/2.webp",
            "thumbnail_url": "/2.webp",
            "label": "",
            "is_current": False,
        },
        {
            "pk": 3,
            "url": "/3.webp",
            "thumbnail_url": "/3-thumb.webp",
            "label": "3 events",
            "is_current": False,
        },
        {
            "pk": 4,
            "url": "/4.webp",
            "thumbnail_url": "/4-thumb.webp",
            "label": "",
            "is_current": False,
        },
    ]
```
