# Chạy lại các test case hộp trắng của U177 (validate_slot_within_event) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U177.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_allows_valid_or_missing_bounds[value2-event2]' `
    'Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_allows_valid_or_missing_bounds[None-event0]' `
    'Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_rejects_after_end' `
    'Unit/bo_test_c2/test_U177_validate_slot_within_event.py::test_validate_slot_within_event_rejects_before_start'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U177 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
