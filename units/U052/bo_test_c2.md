# U052 · `process_image` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 124–184)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U052_process_image.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U052-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 4 → 5 → 7 → 9 → 10 → 9 → 11 → EXIT` | L138→L142 (Sai); L145→L146 (lặp); L145→L155 (thoát vòng lặp); L152→L145 (Sai); L152→L153 (Đúng); L156→L157 (lặp); L156→L158 (thoát vòng lặp) |
| P2 | U052-WB-02 | `START → 14 → 15 → 16 → 18 → 19 → 20 → 21 → 22 → 21 → EXIT` | L166→L167 (Đúng); L176→L178 (Sai); L178→L179 (Đúng); L182→L183 (Đúng); L183→L184 (lặp); L183→thoát hàm (thoát vòng lặp) |
| P3 | U052-WB-03 | `START → 14 → 16 → 17 → 16 → 18 → 20 → EXIT` | L166→L168 (Sai); L176→L177 (Đúng); L176→L178 (Sai); L178→L182 (Sai); L182→thoát hàm (Sai) |
| P4 | U052-WB-04 | `START → 1 → 2 → EXIT` | L138→L139 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U052-WB-01 | P1 | Kịch bản dựng trong test: deletes unidentified image and thumbnails | assert deleted == ["avatar", "default"]; assert saved == [["avatar", "avatar_thumbnail"]] | L138→L142 (Sai); L145→L146 (lặp); L145→L155 (thoát vòng lặp); L152→L145 (Sai); L152→L153 (Đúng); L156→L157 (lặp); L156→L158 (thoát vòng lặp) | Pass |
| U052-WB-02 | P2 | Kịch bản dựng trong test: rotates exif saves webp unlinks and creates thumbnails | assert calls == [("thumbnail", expected_swapped)]; assert not src.exists(); assert thumbs == ["default"] | L166→L167 (Đúng); L176→L178 (Sai); L178→L179 (Đúng); L182→L183 (Đúng); L183→L184 (lặp); L183→thoát hàm (thoát vòng lặp) | Pass |
| U052-WB-03 | P3 | Kịch bản dựng trong test: returns early when save fails and skips unlink for webp | assert thumbs == []; assert src_webp.exists(); assert calls[0][1] == ( image_mod.settings.IMAGE_DEFAULT_MAX_WIDTH, image_mod.settings.IMAGE_DEFAULT_MAX_HEIGHT, ) | L166→L168 (Sai); L176→L177 (Đúng); L176→L178 (Sai); L178→L182 (Sai); L182→thoát hàm (Sai) | Pass |
| U052-WB-04 | P4 | Kịch bản dựng trong test: returns when unidentified and not image field | assert image_mod.process_image(image=image) is None | L138→L139 (Đúng) | Pass |
