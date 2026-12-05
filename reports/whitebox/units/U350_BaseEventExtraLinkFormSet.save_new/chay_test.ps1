# Chạy lại các test case hộp trắng của U350 (BaseEventExtraLinkFormSet.save_new) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U350.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U350_BaseEventExtraLinkFormSet_save_new.py::test_base_event_extra_link_formset_save_new_sets_role_and_respects_commit'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U350 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
