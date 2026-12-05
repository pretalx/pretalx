# Chạy lại các test case hộp trắng của U055 (ReviewDashboard.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U055.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_review_units.py::test_review_dashboard_post_non_pending_warns_unmailed_speakers' `
    'Unit/whitebox/test_orga_views_review_units.py::test_review_dashboard_post_pending_and_error_mix' `
    'Unit/whitebox/test_orga_views_review_units.py::test_review_dashboard_post_all_failed'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U055 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
