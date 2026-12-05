# Chạy lại các test case hộp trắng của U215 (ReviewSubmission.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U215.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_saves_qform_and_optional_tags[False]' `
    'Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_invalid_qform' `
    'Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_invalid_tags_form' `
    'Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py::test_review_submission_form_valid_saves_qform_and_optional_tags[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U215 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
