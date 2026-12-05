# Chạy lại các test case hộp trắng của U044 (ProfilePictureWidget.get_context) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U044.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_forms_widgets_units.py::test_profile_picture_widget_get_context_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U044 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
