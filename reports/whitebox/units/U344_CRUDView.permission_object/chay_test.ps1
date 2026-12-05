# Chạy lại các test case hộp trắng của U344 (CRUDView.permission_object) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U344.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U344_CRUDView_permission_object.py::test_crud_view_permission_object[False-instance-perm-obj]' `
    'Unit/bo_test_c2/test_U344_CRUDView_permission_object.py::test_crud_view_permission_object[True-generic-perm-obj]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U344 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
