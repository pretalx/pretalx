# Chạy lại các test case hộp trắng của U293 (ReviewAssignment.form_type) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U293.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py::test_review_assignment_form_type[None-reviewer]' `
    'Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py::test_review_assignment_form_type[reviewer-reviewer]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U293 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
