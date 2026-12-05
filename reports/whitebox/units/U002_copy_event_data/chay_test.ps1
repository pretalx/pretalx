# Chạy lại các test case hộp trắng của U002 (copy_event_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U002.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_domain_event_units.py::test_copy_event_data_copies_all_relations_and_skips_attributes' `
    'Unit/whitebox/test_event_domain_event_units.py::test_copy_event_data_without_skip_attributes_and_with_existing_rooms'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U002 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
