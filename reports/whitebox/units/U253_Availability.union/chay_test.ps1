# Chạy lại các test case hộp trắng của U253 (Availability.union) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U253.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_models_availability_units.py::test_availability_union_merges_overlapping_and_keeps_disjoint' `
    'Unit/whitebox/test_schedule_models_availability_units.py::test_availability_union_empty_list'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U253 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
