# Chạy lại các test case hộp trắng của U223 (validate_unique_track_name) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U223.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U223_validate_unique_track_name.py::test_validate_unique_track_name_allows_distinct_sibling_names' `
    'Unit/bo_test_c2/test_U223_validate_unique_track_name.py::test_validate_unique_track_name_rejects_duplicate_name' `
    'Unit/bo_test_c2/test_U223_validate_unique_track_name.py::test_validate_unique_track_name_skips_without_event_or_name'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U223 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
