# Chạy lại các test case hộp trắng của U056 (calculate_schedule_changes) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U056.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U056_calculate_schedule_changes.py::test_calculate_schedule_changes_covers_new_canceled_moved_and_duplicates' `
    'Unit/bo_test_c2/test_U056_calculate_schedule_changes.py::test_calculate_schedule_changes_first_schedule'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U056 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
