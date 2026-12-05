# Chạy lại các test case hộp trắng của U068 (Answer.answer_string) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U068.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_date_and_datetime_variants' `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[False-No]' `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_file_and_choice_variants' `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[None-]' `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[True-Yes]' `
    'Unit/whitebox/test_submission_models_question_units.py::test_answer_string_text_variants[number-42-42]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U068 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
