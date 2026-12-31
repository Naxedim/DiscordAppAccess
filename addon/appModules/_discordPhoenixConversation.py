# -*- coding: utf-8 -*-
"""Discord App Access, nouvelle application Discord (Phoenix) : suivre la conversation sans quitter sa place.

Conversation (classe mêlée au document), demandes du joueur du 28/12 :
- les messages qui arrivent sont dits d'eux-mêmes, s'il l'a choisi. Phoenix ne signale aucun ajout : ils sont trouvés en
  comparant la liste des messages d'une relecture à l'autre (_discordPhoenixSurveillance), et dits au réveil suivant,
  jamais entre une touche et ce qu'elle lit ;
- les derniers messages se relisent un par un, sans que le focus ni le curseur bougent ;
- qui est en train d'écrire est dit, comme dans l'ancienne application. Phoenix a la même zone (role status, aria-live
  polite), relue à chaque réveil, un seul petit élément.
Discord annonce aussi certains textes à NVDA (aria-live), qui les dirait une deuxième fois (joueur, 28/12) : annonceDeDiscord
garde pour l'extension ce qu'elle dit déjà.
Arrivees et les fonctions du haut ne parlent ni à NVDA ni à Discord : elles s'essaient seules.
"""

import re
import time

import addonHandler
import controlTypes
from logHandler import log

from . import _discordPhoenixPage as pagePhoenix
from ._discordCommun import _lire, avertir
from ._discordPhoenixLecture import ridDe
from ._discordReglages import (
	ANNONCE_AUTEUR, ANNONCE_SON, CLE_ANNONCE, CLE_HEURE, CLE_LONGUEUR, CLE_MAXIMUM, CLE_NOUVEAUX, HEURE_JAMAIS, HEURE_TOUJOURS,
	ditQuiEcrit, reglage,
)

addonHandler.initTranslation()

Role = controlTypes.Role

# Salon qui vient de s'ouvrir : Phoenix montre d'abord les messages qu'il a gardés, puis ajoute les autres. Pendant ce
# temps (secondes), rien n'est « nouveau ».
CALME_A_L_OUVERTURE = 3.0
# Un message qui arrive porte l'heure qu'il est, à tant de minutes près.
MINUTES_D_ECART = 3
# Annonces de Discord gardées en attente, au plus.
ANNONCES_MAX = 5
# Nouveau message annoncé par un son : hauteur (Hz) et durée (ms).
SON_D_UN_MESSAGE = (1050, 60)
# Message envoyé depuis ce champ : reconnu et tu s'il arrive avant tant de secondes. Part des mots en commun.
DUREE_D_UN_ENVOI = 30.0
MOTS_EN_COMMUN = 0.6
# Il change d'identifiant quand Discord le confirme : cherché parmi tant des derniers messages connus.
RANGS_D_UN_ENVOI = 10
# Relire les derniers messages : après tant de secondes sans s'en servir, on repart du dernier.
DUREE_DE_RELECTURE = 60.0
# Qui écrit : le même texte n'est pas redit avant tant de secondes (la personne s'arrête un instant, puis reprend).
PAS_DEUX_FOIS = 10.0
# Annonce de Discord pendant la lecture des nouveaux messages : gardée tant de secondes, le temps de voir dans la liste si
# c'est celle d'un message, comparée aux derniers, avec au plus tant de mots en plus (« Personne a dit : bonjour »).
ATTENTE_D_UNE_ANNONCE = 1.0
MESSAGES_COMPARES = 10
MOTS_EN_PLUS = 5
# L'élément annoncé est dans la zone d'état : au plus tant de niveaux au-dessus de lui.
NIVEAUX_DE_L_ETAT = 4


def _mots(texte):
	return set(re.findall(r"\w+", (texte or "").lower()))


def _corps(nom):
	"""Le texte d'un message, sans l'auteur ni l'heure : « Auteur , bonjour , 10:07 » -> « bonjour »."""
	return pagePhoenix.HEURE_EN_FIN.sub("", nom).partition(" , ")[2]


def couper(texte, longueur):
	"""Au plus tant de caractères, coupé entre deux mots si possible ; 0 : tout le texte."""
	if not longueur or len(texte) <= longueur:
		return texte
	debut = texte[:longueur + 1]
	mots = debut.rsplit(None, 1)
	# Un seul très long mot à la fin (une adresse) : coupé dedans, sinon presque rien ne serait dit.
	return (mots[0] if len(mots) == 2 and len(mots[0]) >= longueur // 2 else texte[:longueur]).rstrip(" ,")


def texteADire(nom, heure=False, longueur=0, auteurSeul=False):
	"""Le nom que Phoenix donne à un message, tel que NVDA le dit : « Auteur, bonjour » ; heure : avec la date et l'heure ;
	longueur : au plus tant de caractères. auteurSeul : sans le texte, sauf s'il n'y a pas d'auteur (« Personne a rejoint »)."""
	fin = pagePhoenix.HEURE_EN_FIN.search(nom)
	debut = nom[:fin.start()] if fin is not None else nom
	if auteurSeul and debut.partition(" , ")[0].strip():
		debut = debut.partition(" , ")[0]
	texte = debut.replace(" , ", ", ", 1).strip().rstrip(",").rstrip()
	court = couper(texte, longueur)
	if court != texte:
		# Translators: a long new message was not read in full; {message} is the beginning of the message.
		texte = _("{message}, message cut").format(message=court)
	if heure and fin is not None:
		texte += ", " + fin.group(0).strip().lstrip(",").strip()
	return texte


def texteDEtat(noeud):
	"""Le texte de la zone d'état. Ses morceaux d'abord : son nom n'en a parfois que le début (relevé des paramètres)."""
	morceaux = " ".join(pagePhoenix._feuilles(noeud)) or noeud.nom or ""
	return " ".join(morceaux.replace("\ufffc", " ").split())


def annonceUnMessage(annonce, nom):
	"""Vrai si ce que Discord annonce est le message de ce nom : tous les mots du texte, et presque rien d'autre."""
	mots, corps = _mots(annonce), _mots(_corps(nom))
	if not corps:
		# Une image, un émoji : le texte tel quel.
		return bool(_corps(nom).strip()) and _corps(nom).strip() in annonce
	return corps <= mots and len(mots - _mots(nom)) <= MOTS_EN_PLUS


def messagesDe(liste):
	"""Les messages d'une liste (Noeud de l'arbre brut) : [(identifiant, nom)], sans les séparations."""
	trouves = []
	for element in liste.enfants if liste is not None else ():
		message = next((e for e in element.enfants if e.role == Role.GROUPING and e.focalisable and e.nom), None)
		if message is not None and element.rid is not None:
			trouves.append((element.rid, message.brut))
	return trouves


def estDeMaintenant(nom, maintenant=None):
	"""Vrai si l'heure du message est celle qu'il est, à MINUTES_D_ECART près ; None s'il n'en a pas. Sur douze heures :
	« 11:07 PM » et « 23:07 » se valent."""
	heure = pagePhoenix.heureDuNom(nom)
	if heure is None:
		return None
	heures, minutes = [int(n) for n in re.findall(r"\d+", heure)[:2]]
	maintenant = time.localtime() if maintenant is None else maintenant
	ecart = abs(heures * 60 + minutes - maintenant.tm_hour * 60 - maintenant.tm_min) % 720
	return min(ecart, 720 - ecart) <= MINUTES_D_ECART


class Arrivees:
	"""Les messages qui arrivent dans le salon ouvert, d'une lecture de la liste à l'autre."""

	def __init__(self):
		# Identifiant -> nom, à la dernière lecture ; None : la prochaine servira de départ.
		self.connus = None
		self._envois = []

	def oublier(self):
		self.connus = None

	def envoyer(self, texte, maintenant):
		"""Le joueur envoie ce texte : son propre message ne lui sera pas lu."""
		mots = _mots(texte)
		if mots:
			self._envois.append((mots, maintenant + DUREE_D_UN_ENVOI))

	def _estUnEnvoi(self, nom, maintenant):
		"""Les mots dans les deux sens, et un envoi ne tait qu'un message : mieux vaut relire au joueur ce qu'il a écrit que
		taire le message d'un autre."""
		self._envois = [envoi for envoi in self._envois if envoi[1] > maintenant]
		mots = _mots(_corps(nom))
		for envoi in self._envois:
			if len(envoi[0] & mots) >= MOTS_EN_COMMUN * len(envoi[0] | mots):
				self._envois.remove(envoi)
				return True
		return False

	def noter(self, messages, remonte=False, silence=False, maintenant=None):
		"""messages : la liste telle qu'elle est, [(identifiant, nom)]. Rend les noms de ceux qui viennent d'arriver.

		Nouveau : inconnu, et après un message connu (avant, ce sont d'anciens messages chargés en haut). Remonté dans les
		messages, Phoenix recharge aussi des messages en bas : ne comptent alors que ceux qui sont de maintenant.
		Aucun message connu : autre salon, None. silence : tout est noté, rien n'est rendu."""
		maintenant = time.monotonic() if maintenant is None else maintenant
		avant, self.connus = self.connus, dict(messages)
		if not avant:
			return []
		premier = next((rang for rang, (rid, _nom) in enumerate(messages) if rid in avant), None)
		if premier is None:
			return None
		if silence:
			return []
		# Un message envoyé change d'identifiant quand Discord le confirme : même auteur et même texte, l'ancien n'est plus là.
		# L'heure peut changer d'une minute. Les plus anciens partis, Phoenix les a retirés du haut de la liste.
		partis = [texteADire(nom) for rid, nom in list(avant.items())[-RANGS_D_UN_ENVOI:] if rid not in self.connus]
		nouveaux = []
		for rid, nom in messages[premier + 1:]:
			if rid in avant:
				continue
			if texteADire(nom) in partis:
				partis.remove(texteADire(nom))
				continue
			if remonte and not estDeMaintenant(nom):
				continue
			if not self._estUnEnvoi(nom, maintenant):
				nouveaux.append(nom)
		return nouveaux


class Conversation:
	"""Dit ce qui arrive dans la conversation ouverte."""

	_arrivees = None
	# Messages arrivés, pas encore dits.
	_aDire = ()
	_remonteAvant = False
	# Dernier message relu par relireMessage, et quand.
	_messageRelu = None
	_reluA = 0
	# Zone d'état à la dernière lecture (None : pas encore lue, ou page sans conversation) ; dernier texte dit, et quand.
	_etat = None
	_etatDit = None
	_etatDitA = 0
	# Annonces de Discord en attente : (texte, quand).
	_annonces = ()
	_annoncesVues = frozenset()

	def _suivi(self):
		if self._arrivees is None:
			self._arrivees = Arrivees()
		return self._arrivees

	def litLesNouveaux(self):
		return bool(reglage(CLE_NOUVEAUX))

	def messageEnvoye(self, texte):
		self._suivi().envoyer(texte, time.monotonic())

	def _programmer(self):
		super()._programmer()
		if getattr(self, "_horsDiscord", False):
			# Rien n'est lu hors de Discord : au retour, les messages arrivés entre-temps ne sont pas récités.
			self._oublierLesArrivees()
			self._etat = None

	def _oublierLesArrivees(self):
		self._aDire = ()
		self._remonteAvant = False
		if self._arrivees is not None:
			self._arrivees.oublier()

	def _noterLesMessages(self):
		"""À chaque nouvelle page : retient les messages qui viennent d'arriver. Un échec ici ne doit pas empêcher la page."""
		try:
			self._comparerLesMessages()
		except Exception:
			avertir("discordAppAccess : nouveaux messages non cherchés")

	def _comparerLesMessages(self):
		if not self.litLesNouveaux():
			self._oublierLesArrivees()
			return
		zones = getattr(self, "_zones", None)
		if zones is None:
			return
		remonte = bool(getattr(self, "_remonte", False))
		ouverture = time.monotonic() - getattr(self, "_salonOuvertA", -CALME_A_L_OUVERTURE) < CALME_A_L_OUVERTURE
		nouveaux = self._suivi().noter(messagesDe(zones.liste), remonte or self._remonteAvant, silence=ouverture)
		self._remonteAvant = remonte
		# Autre salon : ce qui attendait encore n'est plus dit.
		self._aDire = () if nouveaux is None else tuple(self._aDire) + tuple(nouveaux)

	def _direLaConversation(self):
		"""Au réveil, Discord devant et le clavier calme : dit ce qui attend."""
		try:
			if self.litLesNouveaux() and self._suivi().connus is None:
				# Retour dans Discord, ou lecture tout juste activée : la page n'est refaite que si elle change, et ce
				# changement serait pris pour le départ.
				self._noterLesMessages()
			noms, self._aDire = self._aDire, ()
			if noms:
				self._direLesNouveaux(noms)
		except Exception:
			avertir("discordAppAccess : nouveaux messages non dits")
		try:
			self._direLeChangementDEtat()
		except Exception:
			avertir("discordAppAccess : zone d'état illisible")

		try:
			self._direLesAnnonces()
		except Exception:
			avertir("discordAppAccess : annonces de Discord non dites")

	def annonceDeDiscord(self, obj):
		"""NVDA va dire ce que Discord annonce dans obj. Vrai si l'extension s'en charge : qui écrit (dit au réveil, ou tu si le
		joueur ne le veut pas), et, quand les nouveaux messages sont lus d'eux-mêmes, l'annonce de l'un d'eux."""
		texte = _lire(obj, "name")
		if self._dansLaZoneDEtat(obj) or self._estLEtat(texte):
			self._noterUneAnnonce("qui écrit")
			return True
		if not texte:
			return False
		if not self.litLesNouveaux():
			# NVDA le dit : si la zone d'état se remplit ensuite du même texte, il ne sera pas redit.
			self._etatDit, self._etatDitA = texte, time.monotonic()
			return False
		self._noterUneAnnonce("autre texte")
		self._annonces = tuple(self._annonces)[1 - ANNONCES_MAX:] + ((texte, time.monotonic()),)
		return True

	def _noterUneAnnonce(self, sorte):
		"""Au journal, une fois par sorte et sans le texte : Discord annonce bien lui-même."""
		if sorte not in self._annoncesVues:
			self._annoncesVues |= {sorte}
			log.info("discordAppAccess : annonce de Discord prise par l'extension (%s)" % sorte)

	def _estLEtat(self, texte):
		"""Vrai si ce texte est celui de la zone d'état : Discord peut l'annoncer depuis un autre élément."""
		mots = _mots(texte or "")
		return bool(mots) and mots == _mots(self._quiEcrit() or "")

	def _dansLaZoneDEtat(self, obj):
		zones = getattr(self, "_zones", None)
		etat = zones.noeudDEtat() if zones is not None else None
		if etat is None or etat.rid is None:
			return False
		for _niveau in range(NIVEAUX_DE_L_ETAT):
			if obj is None:
				return False
			if ridDe(obj) == etat.rid:
				return True
			obj = _lire(obj, "parent")
		return False

	def _direLesAnnonces(self):
		"""Dit les annonces de Discord qui ne sont pas celles d'un message : ce message-là vient d'être dit, ou il est du
		joueur."""
		if not self._annonces:
			return
		maintenant = time.monotonic()
		pretes = [texte for texte, quand in self._annonces if maintenant - quand >= ATTENTE_D_UNE_ANNONCE]
		self._annonces = tuple(annonce for annonce in self._annonces if maintenant - annonce[1] < ATTENTE_D_UNE_ANNONCE)
		if not pretes:
			return
		zones = getattr(self, "_zones", None)
		messages = messagesDe(zones.liste)[-MESSAGES_COMPARES:] if zones is not None else []
		import ui
		for texte in pretes:
			if not self._estLEtat(texte) and not any(annonceUnMessage(texte, nom) for _rid, nom in messages):
				ui.message(texte)

	def _quiEcrit(self):
		"""Ce que Discord écrit dans la zone d'état, relu maintenant ; None si la page n'a pas de conversation."""
		zones = getattr(self, "_zones", None)
		noeud = zones.noeudDEtat() if zones is not None else None
		if noeud is None or noeud.element is None:
			return None
		return texteDEtat(self._lireElement(noeud.element))

	def _direLeChangementDEtat(self):
		if not ditQuiEcrit():
			self._etat = None
			return
		avant, self._etat = self._etat, self._quiEcrit()
		maintenant = time.monotonic()
		if not self._etat or avant is None or self._etat == avant:
			return
		if self._etat == self._etatDit and maintenant - self._etatDitA < PAS_DEUX_FOIS:
			return
		self._etatDit, self._etatDitA = self._etat, maintenant
		import ui
		ui.message(self._etat)

	def direQuiEcrit(self):
		"""À la demande, même si ce n'est pas dit de soi-même."""
		import ui
		texte = self._quiEcrit()
		if texte is None:
			# Translators: there is no message list in the current Discord page (friends, settings...).
			ui.message(_("No messages here"))
		else:
			# Translators: nobody is writing a message in the open conversation.
			ui.message(texte or _("Nobody is typing"))

	def relireMessage(self, plusAncien):
		"""Dit le dernier message, puis celui d'avant, ou le suivant. Repart du dernier si l'on a écrit ou navigué depuis.
		Remonté dans les messages, « le dernier » est le dernier chargé par Phoenix : son heure, dite si le joueur le veut, le montre."""
		import ui
		maintenant = time.monotonic()
		zones = getattr(self, "_zones", None)
		messages = messagesDe(zones.liste) if zones is not None else []
		if not messages:
			# Translators: there is no message list in the current Discord page (friends, settings...).
			ui.message(_("No messages here"))
			return
		rangs = {rid: rang for rang, (rid, _nom) in enumerate(messages)}
		rang = rangs.get(self._messageRelu)
		suite = (
			rang is not None and maintenant - self._reluA < DUREE_DE_RELECTURE
			and getattr(self, "_derniereToucheVoulue", 0) <= self._reluA)
		self._reluA = maintenant
		if not suite:
			rang = len(messages) - 1
		elif plusAncien and rang == 0:
			# Translators: the oldest message loaded by Discord was already read.
			ui.message(_("No older message loaded"))
			return
		else:
			rang = rang - 1 if plusAncien else min(rang + 1, len(messages) - 1)
		self._messageRelu, nom = messages[rang]
		ui.message(texteADire(nom, heure=reglage(CLE_HEURE) != HEURE_JAMAIS))

	@staticmethod
	def _direLesNouveaux(noms):
		import ui
		annonce, maximum = reglage(CLE_ANNONCE), max(1, reglage(CLE_MAXIMUM))
		if annonce == ANNONCE_SON:
			# Un seul son, même pour plusieurs messages.
			import tones
			tones.beep(*SON_D_UN_MESSAGE)
			return
		if len(noms) > maximum:
			# Translators: many messages arrived at once in the open channel; {count} is their number, the last ones follow.
			ui.message(_("New messages: {count}").format(count=len(noms)))
		heure, longueur, auteurSeul = reglage(CLE_HEURE) == HEURE_TOUJOURS, reglage(CLE_LONGUEUR), annonce == ANNONCE_AUTEUR
		textes = [texteADire(nom, heure, longueur, auteurSeul) for nom in noms[-maximum:]]
		# Auteurs seuls : chacun une fois, même s'il a écrit plusieurs messages d'affilée.
		for texte in dict.fromkeys(textes) if auteurSeul else textes:
			ui.message(texte)
