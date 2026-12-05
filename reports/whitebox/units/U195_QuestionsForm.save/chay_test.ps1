# Chạy lại các test case hộp trắng của U195 (QuestionsForm.save) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U195.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_forms_question_units.py::test_questions_form_save_uses_default_and_override_targets' `
    'Unit/whitebox/test_submission_forms_question_units.py::test_questions_form_save_raises_when_target_missing'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U195 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
