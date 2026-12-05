# Chạy lại các test case hộp trắng của U324 (ImageField.validate) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U324.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U324_ImageField_validate.py::test_image_field_validate_calls_validate_image_only_for_uploaded_file'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U324 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
