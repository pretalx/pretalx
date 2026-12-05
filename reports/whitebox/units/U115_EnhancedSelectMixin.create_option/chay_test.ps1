# Chạy lại các test case hộp trắng của U115 (EnhancedSelectMixin.create_option) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U115.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_with_instance_fields' `
    'Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_without_instance[-<lambda>-c-]' `
    'Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_without_instance[plain-color_attr-None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U115 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
