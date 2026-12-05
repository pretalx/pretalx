# Chạy lại các test case hộp trắng của U321 (TeamViewSet.invite) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U321.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_api_views_team_units.py::test_team_invite_translates_django_validation_error'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U321 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
