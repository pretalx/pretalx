# Chạy lại các test case hộp trắng của U189 (assert_rendered) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U189.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_render_units.py::test_assert_rendered_accepts_valid_types_and_none_html' `
    'Unit/whitebox/test_mail_domain_render_units.py::test_assert_rendered_rejects_unrendered_strings[plain-body-None-Mail subject must be a FormattedString or SafeString.]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U189 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
