# Chạy lại các test case hộp trắng của U280 (LargeResultSetPaginator.page) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U280.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py::test_large_result_set_paginator_page_empty_first_page_allowed' `
    'Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py::test_large_result_set_paginator_page_empty_later_page_raises_empty_page'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U280 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
