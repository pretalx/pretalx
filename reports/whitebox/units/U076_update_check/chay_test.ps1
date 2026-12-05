# Chạy lại các test case hộp trắng của U076 (update_check) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U076.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_update_check_units.py::test_update_check_200_response_branches[rdata0-None-True-True]' `
    'Unit/whitebox/test_common_update_check_units.py::test_update_check_sets_id_and_stops_in_devserver' `
    'Unit/whitebox/test_common_update_check_units.py::test_update_check_200_response_branches[rdata1-previous_result1-False-True]' `
    'Unit/whitebox/test_common_update_check_units.py::test_update_check_handles_non_200_response' `
    'Unit/whitebox/test_common_update_check_units.py::test_update_check_returns_early_when_disabled'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U076 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
