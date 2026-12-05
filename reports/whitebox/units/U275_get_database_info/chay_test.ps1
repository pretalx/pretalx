# Chạy lại các test case hộp trắng của U275 (get_database_info) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U275.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_update_check_units.py::test_get_database_info_success' `
    'Unit/whitebox/test_common_update_check_units.py::test_get_database_info_falls_back_on_exception'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U275 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
