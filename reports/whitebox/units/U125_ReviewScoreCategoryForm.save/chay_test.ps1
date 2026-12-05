# Chạy lại các test case hộp trắng của U125 (ReviewScoreCategoryForm.save) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U125.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_forms_review_units.py::test_review_score_category_form_save_updates_deletes_and_creates'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U125 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
