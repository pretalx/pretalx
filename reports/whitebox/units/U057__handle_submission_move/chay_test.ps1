# Chạy lại các test case hộp trắng của U057 (_handle_submission_move) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U057.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_changes_units.py::test_handle_submission_move_diff_positive_negative_and_zero'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U057 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
