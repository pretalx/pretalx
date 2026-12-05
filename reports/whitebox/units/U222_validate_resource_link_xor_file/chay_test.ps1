# Chạy lại các test case hộp trắng của U222 (validate_resource_link_xor_file) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U222.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_invalid[-None-provide a link or upload a file]' `
    'Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_invalid[https://example.com/slides.pdf-slides.pdf-cannot do both]' `
    'Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_valid[None-slides.pdf]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U222 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
