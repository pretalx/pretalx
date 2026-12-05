# Chạy lại các test case hộp trắng của U097 (MailDetailForm.save) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U097.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_forms_queued_mail_units.py::test_mail_detail_form_save_clears_text_html_and_resolves_some_speakers' `
    'Unit/whitebox/test_mail_forms_queued_mail_units.py::test_mail_detail_form_save_unchanged_keeps_html_and_skips_speaker_lookup'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U097 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
