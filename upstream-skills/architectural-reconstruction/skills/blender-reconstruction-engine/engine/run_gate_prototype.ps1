param(
    [Parameter(Mandatory = $true)]
    [string]$BlenderPath,
    [string]$OutputDirectory = (Join-Path $PSScriptRoot "outputs\gate-prototype")
)

$ErrorActionPreference = "Stop"
$resolvedBlender = (Resolve-Path -LiteralPath $BlenderPath).Path
$engineRoot = $PSScriptRoot
$inputPath = Join-Path $engineRoot "examples\nonbenchmark_gate_prototype.json"
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$manifestPath = Join-Path $OutputDirectory "component_manifest.json"
$validationPath = Join-Path $OutputDirectory "validation_metadata.json"
$blendPath = Join-Path $OutputDirectory "nonbenchmark_gate_prototype.blend"

& $resolvedBlender --background --python (Join-Path $engineRoot "run_engine.py") -- $inputPath $manifestPath $validationPath $blendPath
if ($LASTEXITCODE -ne 0) { throw "Blender engine execution failed with exit code $LASTEXITCODE." }

@($blendPath, $manifestPath, $validationPath) | ForEach-Object {
    if (-not (Test-Path -LiteralPath $_)) { throw "Expected runtime output was not created: $_" }
}
Write-Output "Generated non-benchmark prototype outputs in $OutputDirectory"
