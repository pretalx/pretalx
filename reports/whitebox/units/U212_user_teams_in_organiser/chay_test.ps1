# Chạy lại các test case hộp trắng của U212 (user_teams_in_organiser) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U212.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U212_user_teams_in_organiser.py::test_user_teams_in_organiser_filters_by_organiser_and_extra_fields'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U212 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
