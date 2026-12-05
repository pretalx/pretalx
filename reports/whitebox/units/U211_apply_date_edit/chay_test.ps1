# Chạy lại các test case hộp trắng của U211 (apply_date_edit) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U211.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_extends_without_moving_or_deleting' `
    'Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_moves_slots_and_deschedules_when_shortened' `
    'Unit/whitebox/test_event_domain_event_units.py::test_apply_date_edit_returns_early_when_no_scheduled_talks'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U211 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
