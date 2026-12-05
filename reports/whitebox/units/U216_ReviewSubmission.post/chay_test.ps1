# Chạy lại các test case hộp trắng của U216 (ReviewSubmission.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U216.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_delegates_to_super' `
    'Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_abstain' `
    'Unit/bo_test_c2/test_U216_ReviewSubmission_post.py::test_review_submission_post_skip_for_now'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U216 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
