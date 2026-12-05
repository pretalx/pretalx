# Chạy lại các test case hộp trắng của U247 (ReviewTable.get_can_see_all_reviews) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U247.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py::test_review_table_get_can_see_all_reviews[None-user0-False]' `
    'Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py::test_review_table_get_can_see_all_reviews[event3-user3-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U247 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
