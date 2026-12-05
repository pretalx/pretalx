# Chạy lại các test case hộp trắng của U179 (SpeakerOrgaSerializer.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U179.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-False-True-False]' `
    'Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[False-False-False-None]' `
    'Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-True-True-True]' `
    'Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_without_event_keeps_availabilities'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U179 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
