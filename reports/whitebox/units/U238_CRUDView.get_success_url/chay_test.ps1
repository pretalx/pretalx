# Chạy lại các test case hộp trắng của U238 (CRUDView.get_success_url) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U238.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_routes_by_action_and_detail_flag[create-False-expected_call2]' `
    'Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_prefers_next_url' `
    'Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_routes_by_action_and_detail_flag[delete-False-expected_call0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U238 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
