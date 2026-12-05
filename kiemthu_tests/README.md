# Thư mục Kiểm thử Độc lập (`kiemthu_tests`)

Thư mục này chứa toàn bộ mã nguồn `pytest` do nhóm viết cho **400 unit (`U001`–`U400`)**, tách biệt hoàn toàn khỏi bộ test gốc `src/tests/`, và được phân tách thành **4 bộ test độc lập theo đúng kỹ thuật kiểm thử** (mỗi unit là một file riêng):

```text
kiemthu_tests/
├── README.md                        ← Hướng dẫn chạy từng bộ test (file này)
├── pytest.ini                       ← Cấu hình pytest riêng (testpaths = Unit, DJANGO_SETTINGS_MODULE = tests.settings)
├── conftest.py                      ← Fixture dùng chung (scopes_disabled, reset cache/locale, stub widget JS)
└── Unit/
    ├── bo_test_phan_hoach/          ← 400 file test Phân hoạch lớp tương đương (1.910 TC)
    │   ├── test_U001_SpeakerProfileForm___init__.py
    │   └── ...
    ├── bo_test_bien/                ← 212 file test Giá trị biên (313 TC)
    ├── bo_test_can_bien/            ← 212 file test Cận biên (404 TC)
    └── bo_test_c2/                  ← 400 file test Hộp trắng phủ nhánh C2 (991 TC chọn / 1.217 item)
```

## Lệnh chạy từng bộ test

Chạy từ thư mục `pretalx/kiemthu_tests/`:

```powershell
# 1. Bộ test Phân hoạch (1.830 passed, 80 xfailed)
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_phan_hoach -q --no-cov -n 4

# 2. Bộ test Giá trị biên (308 passed, 5 xfailed)
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_bien -q --no-cov -n 4

# 3. Bộ test Cận biên (392 passed, 12 xfailed)
..\.venv\Scripts\python.exe -m pytest -c pytest.ini Unit/bo_test_can_bien -q --no-cov -n 4

# 4. Bộ test Hộp trắng C2 (1.217 passed, 100% C2 trên 400 unit)
$env:COVERAGE_FILE="../.wb_cache/.coverage"; $env:PYTHONPATH="../tools/whitebox"
..\.venv\Scripts\python.exe -m pytest Unit/bo_test_c2 -p wb_probe --wb-probe=../reports/whitebox/data/probe_wb.json --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-context=test --cov-report= -q
```

## Chạy riêng tất cả các bộ test của 1 unit (ví dụ `U038`)

```powershell
.\units\U038\chay_unit.ps1
```
