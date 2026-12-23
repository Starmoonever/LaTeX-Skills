param(
  [string]$Entry = "all",
  [switch]$Export,
  [switch]$UseExistingPdf,
  [switch]$Render
)
$ErrorActionPreference = "Stop"
$params = @((Join-Path $PSScriptRoot "build.py"), "--entry", $Entry)
if ($Export) { $params += "--export" }
if ($UseExistingPdf) { $params += "--existing" }
if ($Render) { $params += "--render" }
& python @params
if ($LASTEXITCODE -ne 0) { throw "LaTeX build failed ($LASTEXITCODE)" }
