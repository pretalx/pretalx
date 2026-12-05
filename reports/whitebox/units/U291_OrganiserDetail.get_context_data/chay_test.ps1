# Chạy lại các test case hộp trắng của U291 (OrganiserDetail.get_context_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U291.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py::test_organiser_detail_get_context_data_admin_with_organiser' `
    'Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py::test_organiser_detail_get_context_data_without_delete_button[False-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U291 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
