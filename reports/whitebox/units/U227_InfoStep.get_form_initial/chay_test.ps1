# Chạy lại các test case hộp trắng của U227 (InfoStep.get_form_initial) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U227.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py::test_info_step_get_form_initial_skips_missing_objects' `
    'Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py::test_info_step_get_form_initial_resolves_valid_and_ignores_invalid_params'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U227 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
