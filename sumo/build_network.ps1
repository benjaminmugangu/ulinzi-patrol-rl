# Script reproductible d'extraction OpenStreetMap et conversion SUMO pour Goma (Ticket S1-D2)
# Périmètre pilote : Axe Himbi - Katindo - Les Volcans - Centre-ville (Goma, RDC)
# Boîte englobante GPS : lat [-1.6880, -1.6580], lon [29.2000, 29.2420]

$ErrorActionPreference = "Stop"

$SumoDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$OsmFile = Join-Path $SumoDir "goma.osm"
$NetFile = Join-Path $SumoDir "goma.net.xml"

# 1. Téléchargement OpenStreetMap via Overpass API (routes uniquement pour rapidité et propreté)
$OverpassQuery = "[out:xml][timeout:120];(way[`"highway`"](-1.6880,29.2000,-1.6580,29.2420);>;);out meta;"
$OverpassUrl = "https://overpass-api.de/api/interpreter?data=" + [uri]::EscapeDataString($OverpassQuery)

if (-not (Test-Path $OsmFile)) {
    Write-Host "[1/2] Téléchargement de la carte OSM de Goma via Overpass API..."
    $Headers = @{
        "Accept" = "*/*"
        "User-Agent" = "ULINZI-Master2-Research/1.0 (https://github.com/benjaminmugangu/ulinzi-patrol-rl)"
    }
    Invoke-WebRequest -Uri $OverpassUrl -Headers $Headers -OutFile $OsmFile -TimeoutSec 120
    Write-Host "      Fichier enregistré : $OsmFile ($((Get-Item $OsmFile).Length) octets)"
} else {
    Write-Host "[1/2] Fichier OSM déjà présent : $OsmFile"
}

# 2. Conversion en réseau SUMO via netconvert
# - --geometry.remove : simplifie les nœuds intermédiaires sans intersection
# - --ramps.guess : détecte les bretelles d'accès
# - --junctions.join : fusionne les jonctions trop proches (carrefours complexes)
# - --tls.guess-signals / --tls.discard-simple : feux réalistes aux grands carrefours
# - --keep-edges.by-vclass passenger : conserve uniquement les voies carrossables pour une patrouille motorisée
# - --remove-edges.isolated : supprime les petits îlots totalement isolés
Write-Host "[2/2] Conversion netconvert vers $NetFile..."
& netconvert `
    --osm-files $OsmFile `
    --output-file $NetFile `
    --geometry.remove `
    --ramps.guess `
    --junctions.join `
    --tls.guess-signals `
    --tls.discard-simple `
    --keep-edges.by-vclass passenger `
    --remove-edges.isolated `
    --no-turnarounds.tls `
    --verbose

if ($LASTEXITCODE -ne 0) {
    throw "netconvert a échoué avec le code $LASTEXITCODE"
}

Write-Host "[OK] Réseau SUMO généré avec succès : $NetFile"
