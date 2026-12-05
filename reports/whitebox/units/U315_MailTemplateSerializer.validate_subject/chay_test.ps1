# Chạy lại các test case hộp trắng của U315 (MailTemplateSerializer.validate_subject) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U315.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py::test_mail_template_serializer_validate_subject_creates_temp_template_without_instance' `
    'Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py::test_mail_template_serializer_validate_subject_uses_existing_instance'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U315 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
