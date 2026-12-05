# Chạy lại các test case hộp trắng của U400 (can_view_reviewer_names) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U400.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[phase1-True]' `
    'Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[None-False]' `
    'Unit/bo_test_c2/test_U400_can_view_reviewer_names.py::test_can_view_reviewer_names_branches[phase2-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U400 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
