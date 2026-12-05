# Chạy lại các test case hộp trắng của U036 (ReviewTable._load_all_scores) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U036.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_load_all_scores_can_see_all_reviews[mean-3.0]' `
    'Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_load_all_scores_only_own_reviews' `
    'Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_load_all_scores_empty_rows'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U036 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
