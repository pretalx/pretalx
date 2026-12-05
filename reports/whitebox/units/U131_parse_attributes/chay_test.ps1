# Chạy lại các test case hộp trắng của U131 (parse_attributes) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U131.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U131_parse_attributes.py::test_parse_attributes_empty_and_valid_pairs' `
    'Unit/bo_test_c2/test_U131_parse_attributes.py::test_parse_attributes_rejects_duplicate_attribute' `
    'Unit/bo_test_c2/test_U131_parse_attributes.py::test_parse_attributes_rejects_malformed_pair[card title=]' `
    'Unit/bo_test_c2/test_U131_parse_attributes.py::test_parse_attributes_rejects_unknown_attribute_with_and_without_slots'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U131 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
