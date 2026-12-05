# Chạy lại các test case hộp trắng của U135 (CSVSerializer.format_value) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U135.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U135_CSVSerializer_format_value.py::test_csv_serializer_format_value_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U135 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
