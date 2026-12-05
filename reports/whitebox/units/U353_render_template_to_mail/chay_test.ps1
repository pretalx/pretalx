# Chạy lại các test case hộp trắng của U353 (render_template_to_mail) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U353.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U353_render_template_to_mail.py::test_render_template_to_mail_delegates_and_copies_envelope' `
    'Unit/bo_test_c2/test_U353_render_template_to_mail.py::test_render_template_to_mail_rejects_unsaved_template'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U353 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
