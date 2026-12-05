# Chạy lại các test case hộp trắng của U171 (BulkReview.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U171.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_invalid_htmx_and_non_htmx' `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_valid_htmx[False]' `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_missing_submission_htmx' `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_missing_submission_non_htmx' `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_valid_htmx[True]' `
    'Unit/bo_test_c2/test_U171_BulkReview_post.py::test_bulk_review_post_valid_non_htmx'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U171 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
