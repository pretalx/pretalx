# Chạy lại các test case hộp trắng của U152 (FunctionOrderMixin.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U152.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_single_string_and_expressions' `
    'Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_dict' `
    'Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_none'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U152 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
