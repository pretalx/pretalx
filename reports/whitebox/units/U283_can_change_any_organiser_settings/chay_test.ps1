# Chạy lại các test case hộp trắng của U283 (can_change_any_organiser_settings) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U283.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py::test_can_change_any_organiser_settings[False-teams2-False]' `
    'Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py::test_can_change_any_organiser_settings[True-teams0-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U283 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
