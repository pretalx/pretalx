# Chạy lại các test case hộp trắng của U200 (validate_option_count) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U200.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_validators_question_units.py::test_validate_option_count_raises_on_violation[None-1-None-You selected 0 options.]' `
    'Unit/whitebox/test_submission_validators_question_units.py::test_validate_option_count_valid[None-0-0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U200 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
