# Chạy lại các test case hộp trắng của U261 (RoomViewSet.get_unversioned_serializer_class) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U261.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py::test_room_get_unversioned_serializer_class[GET-False-RoomSerializer]' `
    'Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py::test_room_get_unversioned_serializer_class[GET-True-RoomOrgaSerializer]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U261 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
