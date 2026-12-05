# Chạy lại các test case hộp trắng của U367 (ReviewTable._raw_score) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U367.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py::test_review_table_raw_score[4.26-expected1]' `
    'Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py::test_review_table_raw_score[None-None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U367 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
