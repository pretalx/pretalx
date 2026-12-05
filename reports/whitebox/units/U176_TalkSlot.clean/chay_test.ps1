# Chạy lại các test case hộp trắng của U176 (TalkSlot.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U176.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_models_slot_units.py::test_talk_slot_clean_collects_all_validation_errors' `
    'Unit/whitebox/test_schedule_models_slot_units.py::test_talk_slot_clean_valid_with_visible_room'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U176 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
