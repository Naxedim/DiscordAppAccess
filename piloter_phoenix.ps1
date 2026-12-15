# Pilote Phoenix de l'extérieur pour relever ses fenêtres (essais de l'assistant, avec l'accord du joueur).
# Usage :
#   piloter_phoenix.ps1 clic "Début du nom" [-Droit] [-Rang N]   clic souris au centre de l'élément
#        -Precedent : clique l'élément juste avant (bouton sans nom suivi de sa phrase)
#   piloter_phoenix.ps1 touche "{ESC}"                              touches (syntaxe SendKeys) envoyées à Phoenix
#   piloter_phoenix.ps1 focus "Début du nom"                       met le focus UIA sur l'élément
# Phoenix est d'abord mis au premier plan : ses fenêtres (boîte de réception, menus) se ferment sinon.
param([string]$Action, [string]$Cible, [switch]$Droit, [switch]$Precedent, [int]$Rang = 0)
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes, System.Windows.Forms
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class Pilote {
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, IntPtr e);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern void keybd_event(byte v, byte s, uint f, IntPtr e);
}
"@
# Phoenix d'abord : l'ancien Discord (même nom de processus) peut être ouvert en même temps.
$p = Get-Process Discord -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } |
	Sort-Object { $_.Path -notlike "*phoenix*" } | Select-Object -First 1
if (-not $p) { Write-Output "Phoenix n'est pas ouvert"; exit 1 }
$h = $p.MainWindowHandle
if ([Pilote]::GetForegroundWindow() -ne $h) {
	# Alt relâché : Windows autorise alors le passage au premier plan.
	[Pilote]::keybd_event(0x12, 0, 0, [IntPtr]::Zero); [Pilote]::keybd_event(0x12, 0, 2, [IntPtr]::Zero)
	[Pilote]::SetForegroundWindow($h) | Out-Null
	Start-Sleep -Milliseconds 300
}
function Trouver([string]$debut, [int]$rang) {
	$racine = [System.Windows.Automation.AutomationElement]::FromHandle($h)
	$tous = $racine.FindAll([System.Windows.Automation.TreeScope]::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
	$vus = 0
	foreach ($e in $tous) {
		if ($e.Current.Name -and $e.Current.Name.StartsWith($debut) -and ($Action -ne "focus" -or $e.Current.IsKeyboardFocusable)) {
			if ($vus -eq $rang) { return $e }
			$vus++
		}
	}
	return $null
}
switch ($Action) {
	"clic" {
		$e = Trouver $Cible $Rang
		if (-not $e) { Write-Output "introuvable : $Cible"; exit 1 }
		if ($Precedent) {
			# Bouton sans nom (caméra, partage d'écran) : sa phrase est le texte qui le suit.
			$e = [System.Windows.Automation.TreeWalker]::RawViewWalker.GetPreviousSibling($e)
		}
		$r = $e.Current.BoundingRectangle
		[Pilote]::SetCursorPos([int]($r.X + $r.Width / 2), [int]($r.Y + $r.Height / 2)) | Out-Null
		Start-Sleep -Milliseconds 150
		if ($Droit) { [Pilote]::mouse_event(8, 0, 0, 0, [IntPtr]::Zero); [Pilote]::mouse_event(16, 0, 0, 0, [IntPtr]::Zero) }
		else { [Pilote]::mouse_event(2, 0, 0, 0, [IntPtr]::Zero); [Pilote]::mouse_event(4, 0, 0, 0, [IntPtr]::Zero) }
		Write-Output ("clic : " + $e.Current.ControlType.ProgrammaticName + " " + $e.Current.Name)
	}
	"focus" {
		$e = Trouver $Cible $Rang
		if (-not $e) { Write-Output "introuvable : $Cible"; exit 1 }
		$e.SetFocus()
		Write-Output ("focus : " + $e.Current.ControlType.ProgrammaticName + " " + $e.Current.Name)
	}
	"touche" {
		[System.Windows.Forms.SendKeys]::SendWait($Cible)
		Write-Output ("touches : $Cible (premier plan Phoenix : " + ([Pilote]::GetForegroundWindow() -eq $h) + ")")
	}
	"vk" {
		# Touche virtuelle par son numéro (0x1B Échap, 0x5D Applications), appuyée puis relâchée.
		$code = [byte][Convert]::ToInt32($Cible, 16)
		# Flèches, Inser, Suppr, Début, Fin, pages et Applications sont des touches étendues.
		$etendue = if (($code -ge 0x21 -and $code -le 0x2E) -or $code -eq 0x5D) { 1 } else { 0 }
		[Pilote]::keybd_event($code, 0, $etendue, [IntPtr]::Zero); Start-Sleep -Milliseconds 50
		[Pilote]::keybd_event($code, 0, $etendue -bor 2, [IntPtr]::Zero)
		Write-Output ("touche $Cible (premier plan Phoenix : " + ([Pilote]::GetForegroundWindow() -eq $h) + ")")
	}
	"ou" {
		# L'élément qui a le focus, avec sa valeur (curseur de volume).
		$f = [System.Windows.Automation.AutomationElement]::FocusedElement
		$v = $null
		$m = $null
		if ($f.TryGetCurrentPattern([System.Windows.Automation.RangeValuePattern]::Pattern, [ref]$m)) { $v = $m.Current.Value }
		Write-Output ("focus : " + $f.Current.ControlType.ProgrammaticName + " " + $f.Current.Name + " " + $v)
	}
	default { Write-Output "action inconnue : $Action"; exit 1 }
}
