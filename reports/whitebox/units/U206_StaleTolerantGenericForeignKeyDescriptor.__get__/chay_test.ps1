# Chạy lại các test case hộp trắng của U206 (StaleTolerantGenericForeignKeyDescriptor.__get__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U206.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_delegates_directly_for_non_raise_fetch_mode' `
    'Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_restores_fetch_raise_on_exception' `
    'Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_returns_none_when_model_is_gone'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U206 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
