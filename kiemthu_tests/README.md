# Thư mục Kiểm thử Độc lập (`kiemthu_tests`)

Thư mục này chứa toàn bộ mã nguồn `pytest` do nhóm viết cho 400 unit (`U001`–`U400`), tách biệt hoàn toàn khỏi bộ test gốc `src/tests/`.

## Cấu trúc thư mục

```text
kiemthu_tests/
├── README.md                  ← Hướng dẫn chạy test (file này)
├── pytest.ini                 ← Cấu hình pytest riêng (testpaths = Unit, DJANGO_SETTINGS_MODULE = tests.settings)
├── conftest.py                ← Fixture dùng chung (scopes_disabled, reset cache/locale, stub widget JS)
└── Unit/
    ├── blackbox/              ← Bộ test hộp đen chia theo 9 lô phân hệ (2.627 test case)
    │   ├── api_schedule/
    │   ├── cfp_agenda_person/
    │   ├── common_misc/
    │   ├── common_tables_forms/
    │   ├── common_views_mw/
    │   ├── mail_event/
    │   ├── orga_a/
    │   ├── orga_b/
    │   └── submission/
    └── whitebox/              ← Bộ test hộp trắng phủ nhánh C2 & điều kiện con
```

> Lưu ý: Một số test trong `Unit/blackbox/` sử dụng `tests.factories` và `tests.utils` để dựng dữ liệu DB mẫu của Django; không sao chép hay import các file test có sẵn trong `src/tests/`.

## Lệnh chạy kiểm thử

### 1. Chạy toàn bộ bộ test Hộp đen
Chạy từ thư mục `pretalx/kiemthu_tests/`:

```powershell
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/blackbox -q --no-cov -n 4
```

### 2. Chạy toàn bộ bộ test Hộp trắng & đo C2 (từng test)
Chạy từ thư mục gốc `pretalx/`:

```powershell
.\.venv\Scripts\python.exe tools\whitebox\wb_cfg.py
cd kiemthu_tests
$env:COVERAGE_FILE="../.wb_cache/.coverage"
$env:PYTHONPATH="../tools/whitebox"
..\.venv\Scripts\python.exe -m pytest Unit/whitebox -p wb_probe --wb-probe=../reports/whitebox/data/probe_wb.json --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-context=test --cov-report= -q
cd ..
.\.venv\Scripts\python.exe tools\whitebox\wb_report.py
```

### 3. Chạy lại riêng 1 unit Hộp trắng
Mỗi thư mục trong `reports/whitebox/units/Uxxx_<TênUnit>/` đều có sẵn script `chay_test.ps1`:

```powershell
cd reports\whitebox\units\U038_Submission.editable
.\chay_test.ps1
```
