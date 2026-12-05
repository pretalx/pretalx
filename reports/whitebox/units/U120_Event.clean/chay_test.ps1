# Chạy lại các test case hộp trắng của U120 (Event.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U120.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_models_event_units.py::test_event_clean_normalises_slug_and_validates_uniqueness' `
    'Unit/whitebox/test_event_models_event_units.py::test_event_clean_rejects_date_from_after_date_to' `
    'Unit/whitebox/test_event_models_event_units.py::test_event_clean_rejects_locale_not_in_locales'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U120 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
