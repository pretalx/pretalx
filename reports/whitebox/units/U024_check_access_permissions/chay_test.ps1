# Chạy lại các test case hộp trắng của U024 (check_access_permissions) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U024.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_collects_soft_warnings' `
    'Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_returns_empty_warnings_when_fully_covered' `
    'Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_raises_when_no_team_can_change_teams' `
    'Unit/whitebox/test_event_validators_organiser_units.py::test_check_access_permissions_raises_when_event_has_no_covering_team'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U024 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
