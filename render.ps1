# Render en Windows sin Docker (con un venv local que tenga requirements.txt instalado).
#   .\render.ps1 v07_redes_neuronales        -> 480p rápido
#   .\render.ps1 v07_redes_neuronales h      -> 1080p
#   $env:VOZ="off"; .\render.ps1 demo_corta  -> sin voz ni red
param([Parameter(Mandatory = $true)][string]$Video, [string]$Calidad = "l")
Set-Location $PSScriptRoot
$env:PYTHONPATH = $PSScriptRoot
$manim = if (Test-Path ".\.venv\Scripts\manim.exe") { ".\.venv\Scripts\manim.exe" } else { "manim" }
& $manim "-q$Calidad" --disable_caching --progress_bar none -o "$Video.mp4" "videos\$Video.py" Video
