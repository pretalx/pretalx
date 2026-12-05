# Chạy lại các test case hộp trắng của U346 (OrgaTableMixin._clamp_page_size) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U346.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py::test_orga_table_mixin_clamp_page_size[0-120-120]' `
    'Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py::test_orga_table_mixin_clamp_page_size[50-120-50]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U346 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
