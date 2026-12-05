# Chạy lại các test case hộp trắng của U043 (FrabJsonExporter._get_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U043.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py::test_frab_json_exporter_get_data_builds_full_structure' `
    'Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py::test_frab_json_exporter_get_data_hides_avatar_when_request_avatar_disabled'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U043 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
