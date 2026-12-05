# Chạy lại các test case hộp trắng của U256 (_build_datetime) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U256.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_forms_question_units.py::test_build_datetime_sets_bounds_validators_and_initial[None-None-None-expected_validators1]' `
    'Unit/whitebox/test_submission_forms_question_units.py::test_build_datetime_sets_bounds_validators_and_initial[min_dt0-max_dt0-2026-01-01T12:00:00+00:00-expected_validators0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U256 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
