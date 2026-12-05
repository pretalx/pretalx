# Chạy lại các test case hộp trắng của U284 (render_to_mail) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U284.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_render_units.py::test_render_to_mail_wraps_key_error_as_send_mail_exception' `
    'Unit/whitebox/test_mail_domain_render_units.py::test_render_to_mail_renders_and_truncates_subject'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U284 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
