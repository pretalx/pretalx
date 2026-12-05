# Chạy lại các test case hộp trắng của U055 (ReviewDashboard.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U055.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_non_pending_warns_unmailed_speakers' `
    'Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_pending_and_error_mix' `
    'Unit/bo_test_c2/test_U055_ReviewDashboard_post.py::test_review_dashboard_post_all_failed'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U055 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
