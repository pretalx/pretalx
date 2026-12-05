# Chạy lại các test case hộp trắng của U073 (LogMixin.get_instance_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U073.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U073_LogMixin_get_instance_data.py::test_get_instance_data_handles_exclusions_fk_file_uuid_and_scalar_fields'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U073 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
