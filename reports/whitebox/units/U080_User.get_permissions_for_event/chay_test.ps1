# Chạy lại các test case hộp trắng của U080 (User.get_permissions_for_event) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U080.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_person_models_user_units.py::test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks' `
    'Unit/whitebox/test_person_models_user_units.py::test_get_permissions_for_event_administrator_with_no_teams' `
    'Unit/whitebox/test_person_models_user_units.py::test_get_permissions_for_event_combines_matching_teams_and_track_restrictions' `
    'Unit/whitebox/test_person_models_user_units.py::test_get_permissions_for_event_returns_cached_permissions'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U080 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
