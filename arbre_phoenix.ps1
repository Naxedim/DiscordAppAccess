# Écrit l'arbre UIAutomation de la fenêtre Discord Phoenix en JSON (lecture seule, rien n'est touché).
# Usage : powershell -ExecutionPolicy Bypass -File arbre_phoenix.ps1 SORTIE.json
param([Parameter(Mandatory = $true)][string]$Sortie)

Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes
$A = [System.Windows.Automation.AutomationElement]
# Phoenix d'abord : l'ancien Discord (même nom de processus) peut être ouvert en même temps.
$fenetre = Get-Process Discord -ErrorAction SilentlyContinue | Where-Object MainWindowHandle -ne 0 |
	Sort-Object { $_.Path -notlike "*phoenix*" } | Select-Object -First 1
if (-not $fenetre) { Write-Error "Discord n'est pas ouvert"; exit 1 }
$racine = $A::FromHandle($fenetre.MainWindowHandle)

$cache = New-Object System.Windows.Automation.CacheRequest
$cache.TreeScope = [System.Windows.Automation.TreeScope]::Subtree
$cache.TreeFilter = [System.Windows.Automation.Automation]::RawViewCondition
foreach ($p in @($A::NameProperty, $A::ControlTypeProperty, $A::ClassNameProperty, $A::IsKeyboardFocusableProperty,
		$A::IsEnabledProperty, $A::IsPasswordProperty, $A::RuntimeIdProperty,
		[System.Windows.Automation.TogglePattern]::ToggleStateProperty,
		[System.Windows.Automation.ExpandCollapsePattern]::ExpandCollapseStateProperty,
		[System.Windows.Automation.ValuePattern]::ValueProperty,
		[System.Windows.Automation.SelectionItemPattern]::IsSelectedProperty,
		[System.Windows.Automation.RangeValuePattern]::ValueProperty)) { $cache.Add($p) }
$cache.Push()
$el = $racine.GetUpdatedCache($cache)
$cache.Pop()

function Lire-Propriete($e, $p) {
	$v = $e.GetCachedPropertyValue($p, $true)
	# ReferenceEquals : avec -eq, True -eq NotSupported est vrai (conversion en booléen) et « choisi » était perdu.
	if ([object]::ReferenceEquals($v, [System.Windows.Automation.AutomationElement]::NotSupported)) { return $null }
	return $v
}

function Convertir($e) {
	$bascule = Lire-Propriete $e ([System.Windows.Automation.TogglePattern]::ToggleStateProperty)
	$deplie = Lire-Propriete $e ([System.Windows.Automation.ExpandCollapsePattern]::ExpandCollapseStateProperty)
	$valeur = Lire-Propriete $e ([System.Windows.Automation.ValuePattern]::ValueProperty)
	if ($null -eq $valeur) { $valeur = Lire-Propriete $e ([System.Windows.Automation.RangeValuePattern]::ValueProperty); if ($null -ne $valeur) { $valeur = [string]$valeur } }
	$choisi = Lire-Propriete $e ([System.Windows.Automation.SelectionItemPattern]::IsSelectedProperty)
	[ordered]@{
		type        = $e.Cached.ControlType.Id
		nom         = $e.Cached.Name
		classe      = $e.Cached.ClassName
		focalisable = $e.Cached.IsKeyboardFocusable
		actif       = $e.Cached.IsEnabled
		bascule     = if ($null -ne $bascule) { [int]$bascule } else { $null }
		deplie      = if ($null -ne $deplie) { [int]$deplie } else { $null }
		valeur      = $valeur
		choisi      = if ($null -ne $choisi) { [bool]$choisi } else { $null }
		rid         = @(Lire-Propriete $e $A::RuntimeIdProperty)
		enfants     = @($e.CachedChildren | ForEach-Object { Convertir $_ })
	}
}

Convertir $el | ConvertTo-Json -Depth 100 -Compress | Out-File -Encoding utf8 $Sortie
