# Chạy lại các test case hộp trắng của U187 (validate_key) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U187.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_text_css_units.py::test_validate_key_allows_valid_prefixed_property_values[border-top-1px solid black]' `
    'Unit/whitebox/test_common_text_css_units.py::test_validate_key_allows_acceptable_css_property' `
    'Unit/whitebox/test_common_text_css_units.py::test_validate_key_rejects_disallowed_attribute_in_prefixed_property' `
    'Unit/whitebox/test_common_text_css_units.py::test_validate_key_rejects_disallowed_css_property'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U187 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
