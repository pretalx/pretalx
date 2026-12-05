# Chạy lại các test case hộp trắng của U244 (MailTemplateForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U244.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_forms_template_units.py::test_mail_template_form_init_preserves_existing_instance_event' `
    'Unit/whitebox/test_mail_forms_template_units.py::test_mail_template_form_init_requires_event' `
    'Unit/whitebox/test_mail_forms_template_units.py::test_mail_template_form_init_sets_event_and_required_fields'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U244 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
