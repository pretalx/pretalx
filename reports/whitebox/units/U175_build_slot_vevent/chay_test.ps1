# Chạy lại các test case hộp trắng của U175 (build_slot_vevent) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U175.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_uses_defaults_and_adds_event' `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_uses_explicit_creation_time_and_netloc' `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides0]' `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides1]' `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides2]' `
    'Unit/whitebox/test_schedule_domain_ical_units.py::test_build_slot_vevent_skips_incomplete_slot[overrides3]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U175 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
