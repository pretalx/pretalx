# Chạy lại các test case hộp trắng của U179 (SpeakerOrgaSerializer.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U179.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_api_serializers_speaker_units.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-False-True-False]' `
    'Unit/whitebox/test_api_serializers_speaker_units.py::test_speaker_orga_serializer_init_configures_cfp_fields[False-False-False-None]' `
    'Unit/whitebox/test_api_serializers_speaker_units.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-True-True-True]' `
    'Unit/whitebox/test_api_serializers_speaker_units.py::test_speaker_orga_serializer_init_without_event_keeps_availabilities'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U179 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
