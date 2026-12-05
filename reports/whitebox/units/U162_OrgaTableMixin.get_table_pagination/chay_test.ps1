# Chạy lại các test case hộp trắng của U162 (OrgaTableMixin.get_table_pagination) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U162.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_persists_page_size_for_authenticated_user' `
    'Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_false_for_dragsort' `
    'Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_false_for_print' `
    'Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_skips_preference_when_unauthenticated'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U162 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
