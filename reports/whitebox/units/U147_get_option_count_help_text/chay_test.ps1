# Chạy lại các test case hộp trắng của U147 (get_option_count_help_text) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U147.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-2-2-Please select exactly 2 options.]' `
    'Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-2-None-Please select at least 2 options.]' `
    'Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-None-4-Please select at most 4 options.]' `
    'Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[Base help-0-0-Base help]' `
    'Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[Base help-1-3-Base help Please select between 1 and 3 options.]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U147 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
