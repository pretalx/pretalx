# Chạy lại các test case hộp trắng của U398 (reviewer_can_create_tags) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U398.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[phase1-True]' `
    'Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[None-False]' `
    'Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py::test_reviewer_can_create_tags_branches[phase2-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U398 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
