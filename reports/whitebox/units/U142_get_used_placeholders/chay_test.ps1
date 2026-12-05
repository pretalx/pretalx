# Chạy lại các test case hộp trắng của U142 (get_used_placeholders) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U142.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[text5-expected5]' `
    'Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[-expected1]' `
    'Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[12345-expected7]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U142 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
