# U071 · `ProfilePictureWidget.picture_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U071-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 12 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → EXIT` | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) |
| P2 | U071-WB-02 | `START → 1 → 2 → 1 → 3 → 12 → EXIT` | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U071-WB-01 | P1 | Kịch bản dựng trong test: profile picture widget picture options lists other pictures | assert options["current_picture"] == { "pk": 1, "url": "/1.webp", "thumbnail_url": "/1-thumb.webp", }; assert options["other_pictures"] == [ { "pk": 1, "url": "/1.webp", "thumbnail_url": "/1-thumb.webp", "label": "Conf A", "is_current": True, }, { "pk": 2, "url": "/2.webp", "thumbnail_url": "/2.web… | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) | Pass |
| U071-WB-02 | P2 | Kịch bản dựng trong test: profile picture widget picture options without user or upload only | assert widget.picture_options == {"current_picture": None, "other_pictures": []}; assert widget_upload_only.picture_options == { "current_picture": {"pk": 2, "url": "/b.webp", "thumbnail_url": "/b.webp"}, "other_pictures": [], } | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) | Pass |
