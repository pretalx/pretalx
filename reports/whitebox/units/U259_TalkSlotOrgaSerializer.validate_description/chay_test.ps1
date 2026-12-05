# Chạy lại các test case hộp trắng của U259 (TalkSlotOrgaSerializer.validate_description) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U259.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py::test_talk_slot_orga_serializer_validate_description_allows_break_slot[None]' `
    'Unit/bo_test_c2/test_U259_TalkSlotOrgaSerializer_validate_description.py::test_talk_slot_orga_serializer_validate_description_rejects_submission_slot'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U259 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
