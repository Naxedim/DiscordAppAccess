# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : le correcteur d'orthographe de Windows.

Phoenix ne dit pas à NVDA quels mots sont faux (sa zone d'écriture n'a aucun attribut de texte, vu le 14/12).
On demande au correcteur de Windows (Windows 8 et suivants), celui qu'Edge et Chrome utilisent sous Windows :
rien à télécharger, les dictionnaires des langues installées. Pur ctypes (interfaces COM de spellcheck.h).
"""

import ctypes
import unicodedata
from ctypes import POINTER, byref, c_int, c_long, c_ulong, c_void_p, c_wchar_p, cast

CLSID_FABRIQUE = "{7AB36653-1796-484B-BDFA-E74F1DB7C1DC}"
IID_FABRIQUE = "{8E018A9D-2415-4677-BF08-794EA61F94BB}"
CLSCTX_INPROC_SERVER = 1
S_OK = 0

# Rangs des méthodes dans les tables virtuelles (ordre de spellcheck.h ; 0 à 2 : IUnknown).
RELEASE = 2
FABRIQUE_LANGUES, FABRIQUE_PRISE_EN_CHARGE, FABRIQUE_CREER = 3, 4, 5
CORRECTEUR_VERIFIER, CORRECTEUR_SUGGERER, CORRECTEUR_AJOUTER, CORRECTEUR_IGNORER = 4, 5, 6, 7
ENUM_SUIVANT = 3
ERREUR_DEBUT, ERREUR_LONGUEUR = 3, 4
# Pas plus de propositions dans un menu.
SUGGESTIONS_MAX = 8


class _GUID(ctypes.Structure):
	_fields_ = [("Data1", c_ulong), ("Data2", ctypes.c_ushort), ("Data3", ctypes.c_ushort), ("Data4", ctypes.c_ubyte * 8)]


def _guid(texte):
	valeur = _GUID()
	ctypes.oledll.ole32.CLSIDFromString(c_wchar_p(texte), byref(valeur))
	return valeur


def _methode(pointeur, rang, *types):
	table = cast(pointeur, POINTER(POINTER(c_void_p)))[0]
	fonction = ctypes.WINFUNCTYPE(c_long, c_void_p, *types)(table[rang])
	return lambda *arguments: fonction(pointeur, *arguments)


def _liberer(pointeur):
	if pointeur:
		_methode(pointeur, RELEASE)()


def _chaines(enumeration):
	"""Les chaînes d'un IEnumString, libérées au fur et à mesure."""
	resultat = []
	if not enumeration:
		return resultat
	suivant = _methode(enumeration, ENUM_SUIVANT, c_ulong, POINTER(c_void_p), POINTER(c_ulong))
	try:
		while True:
			chaine, lues = c_void_p(), c_ulong(0)
			if suivant(1, byref(chaine), byref(lues)) != S_OK or not lues.value:
				break
			resultat.append(ctypes.wstring_at(chaine.value))
			ctypes.windll.ole32.CoTaskMemFree(chaine)
	finally:
		_liberer(enumeration)
	return resultat


def _fabrique():
	"""La fabrique de correcteurs de Windows, à libérer par l'appelant."""
	fabrique = c_void_p()
	ctypes.oledll.ole32.CoCreateInstance(
		byref(_guid(CLSID_FABRIQUE)), None, CLSCTX_INPROC_SERVER, byref(_guid(IID_FABRIQUE)), byref(fabrique))
	return fabrique


def _languesDe(fabrique):
	enumeration = c_void_p()
	if _methode(fabrique, FABRIQUE_LANGUES, POINTER(c_void_p))(byref(enumeration)) != S_OK:
		return []
	return _chaines(enumeration)


def languesInstallees():
	"""Les langues que Windows sait corriger (« fr-FR »), pour le panneau des paramètres. Lève OSError sans correcteur."""
	fabrique = _fabrique()
	try:
		return _languesDe(fabrique)
	finally:
		_liberer(fabrique)


class Correcteur:
	"""Le correcteur de Windows pour une langue (« fr-FR »). Lève OSError si Windows n'en a pas."""

	def __init__(self, langues):
		fabrique = _fabrique()
		self._correcteur = c_void_p()
		try:
			self.langue = self._choisirLangue(fabrique, langues)
			if self.langue is None:
				raise OSError("aucune langue du correcteur de Windows pour %r" % (langues,))
			if _methode(fabrique, FABRIQUE_CREER, c_wchar_p, POINTER(c_void_p))(self.langue, byref(self._correcteur)) != S_OK:
				raise OSError("correcteur de Windows indisponible pour %s" % self.langue)
		finally:
			_liberer(fabrique)

	@staticmethod
	def _choisirLangue(fabrique, langues):
		prise = _methode(fabrique, FABRIQUE_PRISE_EN_CHARGE, c_wchar_p, POINTER(c_int))
		for langue in langues:
			oui = c_int(0)
			if langue and prise(langue, byref(oui)) == S_OK and oui.value:
				return langue
		# Sinon une langue installée qui commence pareil (« fr » : « fr-FR »).
		installees = _languesDe(fabrique)
		for langue in langues:
			prefixe = (langue or "").split("-")[0].lower()
			for installee in installees:
				if prefixe and installee.lower().split("-")[0] == prefixe:
					return installee
		return None

	def fautes(self, texte):
		"""Les fautes du texte : (début, longueur) en caractères Python."""
		if not texte or not texte.strip():
			return []
		enumeration = c_void_p()
		if _methode(self._correcteur, CORRECTEUR_VERIFIER, c_wchar_p, POINTER(c_void_p))(texte, byref(enumeration)) != S_OK:
			return []
		fautes = []
		suivant = _methode(enumeration, ENUM_SUIVANT, POINTER(c_void_p))
		try:
			while True:
				erreur = c_void_p()
				if suivant(byref(erreur)) != S_OK or not erreur:
					break
				try:
					debut, longueur = c_ulong(0), c_ulong(0)
					_methode(erreur, ERREUR_DEBUT, POINTER(c_ulong))(byref(debut))
					_methode(erreur, ERREUR_LONGUEUR, POINTER(c_ulong))(byref(longueur))
					fautes.append((debut.value, longueur.value))
				finally:
					_liberer(erreur)
		finally:
			_liberer(enumeration)
		return _enCaracteresPython(texte, fautes)

	def suggestions(self, mot):
		enumeration = c_void_p()
		if _methode(self._correcteur, CORRECTEUR_SUGGERER, c_wchar_p, POINTER(c_void_p))(mot, byref(enumeration)) != S_OK:
			return []
		return _chaines(enumeration)[:SUGGESTIONS_MAX]

	def ignorer(self, mot):
		"""Ce mot n'est plus une faute jusqu'à la fin de la session de Windows."""
		_methode(self._correcteur, CORRECTEUR_IGNORER, c_wchar_p)(mot)

	def ajouter(self, mot):
		"""Ce mot entre dans le dictionnaire personnel de Windows (partagé avec Edge, Word...)."""
		_methode(self._correcteur, CORRECTEUR_AJOUTER, c_wchar_p)(mot)

	def __del__(self):
		try:
			_liberer(self._correcteur)
		except Exception:
			pass


def _enCaracteresPython(texte, fautes):
	"""Windows compte en unités UTF-16 : un émoji y vaut 2. Remet les positions en caractères Python."""
	if all(ord(c) < 0x10000 for c in texte):
		return fautes
	versPython, unite = {}, 0
	for rang, caractere in enumerate(texte):
		versPython[unite] = rang
		unite += 2 if ord(caractere) >= 0x10000 else 1
	versPython[unite] = len(texte)
	resultat = []
	for debut, longueur in fautes:
		if debut in versPython and debut + longueur in versPython:
			resultat.append((versPython[debut], versPython[debut + longueur] - versPython[debut]))
	return resultat


def langues(langueNVDA, langueWindows, choisie=""):
	"""Les langues à essayer, de la plus précise à la plus large : « fr_FR » donne « fr-FR » puis « fr ». choisie : celle des
	paramètres, d'abord ; retirée de Windows depuis, les autres servent."""
	resultat = []
	for langue in (choisie, langueNVDA, langueWindows):
		langue = (langue or "").replace("_", "-")
		for essai in (langue, langue.split("-")[0]):
			if essai and essai not in resultat:
				resultat.append(essai)
	return resultat


def langueDeWindows():
	tampon = ctypes.create_unicode_buffer(85)
	if ctypes.windll.kernel32.GetUserDefaultLocaleName(tampon, len(tampon)):
		return tampon.value
	return None


def motAutour(texte, position):
	"""Le mot qui contient position (ou qui finit juste avant) : (début, fin), ou None."""
	def estLettre(c):
		return c.isalnum() or c in "'’-"
	if position < 0:
		# Caractère tapé au tout début de la zone (ou zone vidée entre-temps) : aucun mot avant (journal du 15/12,
		# erreur sur une zone vide).
		return None
	if position > len(texte):
		position = len(texte)
	debut = position
	if (debut >= len(texte) or not estLettre(texte[debut])) and debut > 0 and estLettre(texte[debut - 1]):
		debut -= 1
	if debut >= len(texte) or not estLettre(texte[debut]):
		return None
	while debut > 0 and estLettre(texte[debut - 1]):
		debut -= 1
	fin = debut
	while fin < len(texte) and estLettre(texte[fin]):
		fin += 1
	return debut, fin


# Remplacer un mot : flèches droite jusqu'à sa fin, retour arrière sur toute sa longueur, puis le mot corrigé.
# Ce sont des messages postés à la fenêtre de Phoenix (WM_KEYDOWN/UP, WM_CHAR), pas de vraies touches : ils
# passent dans l'ordre, d'un seul coup (SendInput perdait les lettres envoyées avec les retours arrière, 14/12),
# sans dépendre des touches que tient l'utilisateur ni passer par NVDA (essai de l'assistant, 15/12).
VK_DROITE, VK_RETOUR_ARRIERE = 0x27, 0x08
WM_KEYDOWN, WM_KEYUP, WM_CHAR = 0x0100, 0x0101, 0x0102
# lParam : une répétition ; au relâchement, touche déjà enfoncée et relâchée (bits 30 et 31).
APPUI, RELACHE = 0x00000001, 0xC0000001


def partieAChanger(mot, nouveau):
	"""(nombre de caractères à effacer à la fin du mot, texte à taper) : le début commun aux deux mots reste en place.
	Un accent combinant n'est jamais séparé de sa lettre : Discord efface les deux ensemble."""
	commun = 0
	while commun < min(len(mot), len(nouveau)) and mot[commun] == nouveau[commun]:
		commun += 1
	while commun and any(unicodedata.combining(c) for c in mot[commun:commun + 1] + nouveau[commun:commun + 1]):
		commun -= 1
	return len(mot) - commun, nouveau[commun:]


def messagesDeRemplacement(versLaFin, aEffacer, texte):
	"""Les messages (message, wParam, lParam) qui remplacent le mot."""
	messages = []
	for vk, nombre in ((VK_DROITE, versLaFin), (VK_RETOUR_ARRIERE, aEffacer)):
		for _rang in range(max(0, nombre)):
			messages += [(WM_KEYDOWN, vk, APPUI), (WM_KEYUP, vk, RELACHE)]
	octets = texte.encode("utf-16-le")
	for rang in range(0, len(octets), 2):
		messages.append((WM_CHAR, int.from_bytes(octets[rang:rang + 2], "little"), APPUI))
	return messages
