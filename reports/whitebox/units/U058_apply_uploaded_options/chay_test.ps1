# Chạy lại các test case hộp trắng của U058 (apply_uploaded_options) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U058.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_merges_multilingual_i18n_options' `
    'Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_replaces_answers_and_options' `
    'Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_monolingual_with_only_existing_options_in_place' `
    'Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_returns_early_for_empty_options'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U058 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
