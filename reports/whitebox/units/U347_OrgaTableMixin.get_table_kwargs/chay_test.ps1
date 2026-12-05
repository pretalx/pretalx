# Chạy lại các test case hộp trắng của U347 (OrgaTableMixin.get_table_kwargs) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U347.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py::test_orga_table_mixin_get_table_kwargs[FS-True]' `
    'Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py::test_orga_table_mixin_get_table_kwargs[None-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U347 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
