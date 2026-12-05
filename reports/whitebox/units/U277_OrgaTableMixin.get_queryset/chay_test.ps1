# Chạy lại các test case hộp trắng của U277 (OrgaTableMixin.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U277.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py::test_orga_table_mixin_get_queryset_falls_back_to_super' `
    'Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py::test_orga_table_mixin_get_queryset_uses_custom_table_base_queryset'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U277 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
