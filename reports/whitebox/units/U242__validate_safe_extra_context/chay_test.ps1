# Chạy lại các test case hộp trắng của U242 (_validate_safe_extra_context) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U242.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_context_units.py::test_validate_safe_extra_context_accepts_empty_and_allowed_types' `
    'Unit/whitebox/test_mail_domain_context_units.py::test_validate_safe_extra_context_rejects_untrusted_types[bad_value1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U242 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
