# DESCRIPTION COMPLÈTE — PLATEFORME SIG PATRIMOINE COMMUNAL
## Document de contexte pour développement IA

---

## 1. PRÉSENTATION GÉNÉRALE

Il s'agit d'une plateforme web de gestion du patrimoine immobilier communal développée dans le cadre d'un marché public passé entre la **Commune de Casablanca** et un prestataire spécialisé en topographie et gestion foncière. Le prestataire intervient sur le **Lot 3**, couvrant trois arrondissements : **Sidi Bernoussi**, **Aïn Sebaâ / Hay Mohammadi** et **El Fida / Mers Sultan**.

Le marché porte sur **1 700 biens immobiliers communaux** et se déroule sur **18 mois**. Il est structuré autour de deux missions principales :

- **Mission 1** — Régularisation du domaine public communal : identification et transfert des titres fonciers supports des voiries, jardins et équipements issus des lotissements
- **Mission 2** — Actualisation du sommier de consistance : inventaire exhaustif, inspection terrain, dossiers techniques et diagnostic foncier de chaque bien

La plateforme est le **système central de gestion opérationnelle** de ce projet. Elle n'est pas un produit générique — elle est conçue spécifiquement pour ce marché, ses contraintes légales marocaines et ses livrables contractuels.

---

## 2. CADRE LÉGAL ET NORMATIF

Toute la plateforme est construite autour de ces textes officiels marocains qui définissent la structure des données et des livrables :

- **Loi 57-19** — Code de gestion des biens immobiliers des collectivités territoriales (14/07/2021)
- **Circulaire Ministre de l'Intérieur du 03/12/2021** — Identification et immatriculation du patrimoine public
- **Arrêté conjoint n° 3710.21 du 14/09/2022** — Modèle officiel du sommier de consistance, données obligatoires et modalités de tenue. C'est ce texte qui définit exactement les colonnes et champs de la fiche bien
- **Dahir 12/08/1913** — Régime de l'immatriculation foncière
- **Loi 25-90** — Lotissements et groupes d'habitation
- **Loi 12-90** — Code de l'urbanisme

Le système de coordonnées utilisé pour tous les levés et géoréférencements est **Lambert Maroc** avec nivellement **NGM**.

---

## 3. UTILISATEURS ET PROFILS D'ACCÈS

La plateforme distingue trois profils aux droits strictement délimités :

### Profil 1 — Maître d'Ouvrage (Commune de Casablanca)
- Consultation du tableau de bord et des statistiques d'avancement
- Consultation de la carte SIG et des fiches bien
- Consultation des cas d'apurement
- Consultation de la bibliothèque documentaire
- Téléchargement des livrables validés
- Export des données SIG
- **Aucune modification, aucune saisie, aucune suppression**

### Profil 2 — Chef de projet (Prestataire)
- Accès complet en lecture et écriture sur tous les modules
- Validation et rejet des fiches soumises par les techniciens
- Création, modification et suivi des cas d'apurement
- Upload et gestion de la bibliothèque documentaire
- Génération du sommier de consistance officiel
- Export des Shapefiles et livrables

### Profil 3 — Technicien terrain (Prestataire)
- Saisie des fiches bien depuis l'application mobile
- Accès limité au Lot 3 uniquement
- Soumission des fiches au workflow de validation
- Consultation de la bibliothèque documentaire
- **Pas d'accès aux cas d'apurement**
- **Pas d'upload de documents de référence**
- **Pas de suppression**

### Règle transversale
La **suppression de données est désactivée pour tous les profils**. Toute modification est tracée dans un log automatique contenant l'identité de l'auteur, la date et la nature de la modification — conformément à l'obligation de traçabilité de l'Arrêté 3710.21.

---

## 4. MODULES DE LA PLATEFORME

La plateforme est composée de **7 modules** :

---

### MODULE 1 — Tableau de bord

**Interface desktop uniquement. Accessible aux 3 profils.**

Objectif : donner une vision synthétique et en temps réel de l'avancement du projet sur le Lot 3.

Contenu :
- KPIs principaux : nombre de biens inventoriés, dossiers complets, cas d'apurement ouverts, pourcentage d'avancement global
- Avancement par arrondissement (Sidi Bernoussi / Aïn Sebaâ-Hay Mohammadi / El Fida-Mers Sultan) avec barres de progression
- Répartition des biens par statut foncier : immatriculés / en cours d'immatriculation / non immatriculés
- Fil d'activité récente : dernières actions effectuées sur la plateforme (fiches soumises, validées, cas d'apurement mis à jour, documents uploadés) avec horodatage et auteur
- Jalons à venir : prochaines échéances contractuelles avec délai restant et indicateur d'urgence

Toutes les données du tableau de bord sont calculées automatiquement à partir des fiches saisies — aucune saisie manuelle de statistiques.

---

### MODULE 2 — Carte SIG Interactive

**Interface desktop. Accessible aux 3 profils.**

Objectif : visualisation géospatiale en temps réel de tous les biens du Lot 3, avec superposition de couches thématiques.

Contenu et fonctionnalités :
- Carte interactive centrée sur les 3 arrondissements du Lot 3
- Chaque bien est représenté par un point géolocalisé dont la couleur encode son statut foncier :
  - Bleu : immatriculé, dossier en cours
  - Vert : dossier complet et validé
  - Orange : immatriculation en cours ou dossier incomplet
  - Rouge : non immatriculé ou cas d'apurement ouvert
- Les voiries et emprises à régulariser (Mission 1) sont représentées par des tracés linéaires en tirets distinguant les voiries transférées des voiries à régulariser
- Filtres par : mission (M1 / M2), statut foncier, arrondissement, cas d'apurement ouvert
- Superposition de couches externes : plan cadastral (DWG importé), plans d'aménagement des 3 arrondissements, orthophotos
- Clic sur un bien → ouverture de la fiche bien correspondante
- Export des données filtrées en **Shapefile (.shp)** et **KML**
- Outils de zoom, navigation et mesure de distance

---

### MODULE 3 — Biens Immobiliers (Liste)

**Interface desktop. Accessible aux 3 profils.**

Objectif : accès tabulaire à l'ensemble des biens du Lot 3 avec filtres et recherche.

Contenu :
- Liste paginée de tous les biens avec colonnes : référence TF, désignation, type, arrondissement, nature du domaine, statut d'immatriculation, statut du dossier, cas d'apurement lié
- Filtres par arrondissement, type de bien, statut foncier, statut dossier
- Barre de recherche par référence TF ou désignation
- Clic sur un bien → ouverture de la fiche bien
- Bouton "Nouveau bien" (Chef de projet uniquement)

---

### MODULE 4 — Fiche Bien

**Interface desktop + application mobile pour la saisie terrain.**

Objectif : saisie, consultation et gestion de chaque bien immobilier communal. C'est le module central de la plateforme — toutes les données saisies ici alimentent automatiquement la carte SIG, le tableau de bord, le sommier de consistance et les livrables.

#### Structure de la fiche (9 sections, 43 champs)

Basée sur l'Arrêté 3710.21 + exigences CPS Missions 1 et 2 :

**Section 1 — Identité du bien** *(5 champs, toujours visible)*
- Numéro d'enregistrement (auto-généré)
- Arrondissement (liste : Sidi Bernoussi / Aïn Sebaâ-Hay Mohammadi / El Fida-Mers Sultan)
- Désignation du bien (texte libre)
- Type de bien (liste : terrain nu / bâtiment / voirie / espace vert / équipement public)
- Nature du domaine (liste : **domaine public** / **domaine privé**) → détermine le modèle de sommier généré

**Section 2 — Références foncières** *(6 champs, toujours visible)*
- Numéro du titre foncier (TF)
- Date d'inscription au TF
- Statut d'immatriculation (liste : immatriculé / en cours / non immatriculé)
- Référence cadastrale
- Date d'enregistrement cadastral
- Superficie totale (m²)

**Section 3 — Localisation** *(4 champs, toujours visible)*
- Adresse complète (quartier, rue, numéro)
- Coordonnée Lambert X
- Coordonnée Lambert Y
- Niveau NGM (Z)

Sur mobile, les coordonnées X/Y/Z sont capturées automatiquement par GPS.

**Section 4 — Mode d'acquisition** *(4 champs, toujours visible)*
- Mode d'acquisition (liste : achat / cession lotisseur / hiba / legs / expropriation / transfert administratif / décision judiciaire / échange)
- Date d'acquisition
- Prix d'acquisition en DH (0 si gratuit)
- Référence acte / décision

**Section 5 — Affectation et usage** *(4 champs, toujours visible)*
- Affectation urbanistique (liste : équipement public / voirie / espace vert / zone résidentielle / zone commerciale / zone industrielle / non définie)
- Base légale classement domaine public (texte — visible uniquement si domaine public)
- Usage réel actuel (liste : vacant / usage communal / loué / occupé illégalement / en construction / abandonné)
- Valeur vénale estimée (DH)

**Section 6 — Occupation par tiers** *(8 champs, visible uniquement si usage réel = loué ou occupé)*
- Type d'occupation (location / occupation temporaire autorisée / occupation illégale / mise en hypothèque)
- Nom de l'occupant / locataire
- Date début occupation / bail
- Durée (mois)
- Montant redevance / loyer (DH)
- Taux d'augmentation (%)
- Modalités de paiement
- Référence sortie du domaine

**Section 7 — État physique** *(5 champs, toujours visible)*
- État général (liste : nu / construit bon état / construit dégradé / en construction / en ruine)
- Superficie bâtie en m² (visible uniquement si construit)
- Nombre de niveaux (visible uniquement si construit)
- Desserte / accès (liste : bonne / moyenne / difficile)
- Observations terrain (texte libre)

**Section 8 — Documents collectés** *(checklist 10 documents avec upload, toujours visible)*

Chaque document = case à cocher + upload de fichier :
1. Certificat de propriété (ANCFCC) — obligatoire
2. Plan cadastral — obligatoire
3. Note de renseignement urbanistique (AU) — obligatoire
4. Plan topographique géoréférencé — obligatoire
5. Photos terrain géolocalisées — obligatoire
6. Cahier des charges lotissement — si voirie/lotissement
7. Acte d'acquisition / décision de transfert — obligatoire
8. Autorisation de construire — si construit
9. Attestation de réception — si construit
10. Contrat / bail / convention d'occupation — si occupé

Le statut "dossier complet" est calculé automatiquement selon les documents obligatoires pour le type de bien.

**Section 9 — Apurement foncier** *(2 champs, visible uniquement si problème identifié)*
- Problème foncier identifié (oui / non)
- Lien vers le cas d'apurement correspondant (entité séparée dans le système)

#### Génération du sommier de consistance

Bouton "Générer sommier" disponible sur chaque fiche validée. La plateforme génère automatiquement la fiche sommier de consistance officielle **bilingue français/arabe**, conforme à l'Arrêté 3710.21 :
- **القسم الأول** (domaine public) si nature du domaine = domaine public
- **القسم الثاني** (domaine privé) si nature du domaine = domaine privé

Chaque champ de la fiche est mappé sur la colonne correspondante du modèle officiel. Export en PDF et tableur.

#### Statut et traçabilité (auto-renseigné)
- Statut global du dossier (à démarrer / en inspection / en cours / complet / transmis MO)
- Créé par (utilisateur connecté)
- Date de création
- Dernière modification par
- Date de dernière modification
- Log complet des modifications

---

### MODULE 5 — Workflow de Validation

**Interface desktop. Chef de projet uniquement pour la validation.**

Objectif : structurer le circuit de validation interne des fiches entre techniciens et Chef de projet, garantissant la qualité des dossiers avant intégration définitive.

Circuit en 3 étapes :
1. **Soumission** — le technicien soumet la fiche depuis l'application mobile après la visite terrain
2. **Révision** — le Chef de projet examine la fiche, vérifie la complétude de chaque section et valide ou retourne avec instructions
3. **Intégration** — la fiche validée est intégrée dans la base SIG, la carte est mise à jour, le sommier est généré

Interface du workflow :
- Liste des fiches en attente de validation avec indicateur de complétude par section (identité ✓ / foncier ✓ / documents 6/10 etc.)
- Vue détaillée de chaque fiche avec possibilité de valider ou retourner
- Notification automatique au technicien en cas de retour avec instructions

---

### MODULE 6 — Cas d'Apurement Foncier

**Interface desktop. Chef de projet en accès complet. MO en consultation.**

Objectif : piloter les procédures de régularisation foncière identifiées lors des Missions 1 et 2. Chaque cas est une entité autonome liée à un ou plusieurs biens, documentant intégralement la procédure à engager.

#### Contenu d'un cas d'apurement
- Référence du cas (auto-générée : CAP-XXX)
- Bien(s) immobilier(s) lié(s)
- Type de procédure (liste — voir procédures ci-dessous)
- Statut global (à lancer / en cours / bloqué / clôturé)
- Administrations à saisir
- Checklist interactive des étapes avec statut individuel (à faire / en cours / fait / bloqué)
- Pour chaque étape : administration responsable, délai prévisionnel, documents à produire, frais applicables
- Champ de blocage : description de l'obstacle + action corrective engagée
- Délai global prévisionnel
- Coût total estimé (DH)
- Notes et observations libres

#### Procédures documentées dans le système

**Procédure 1 — Transfert de titre mère (lotisseur → Commune)**
8 étapes couvrant : constitution du dossier archive lotissement → vérification TF à la CF → obtention note de renseignement AU → délibération du Conseil communal → rédaction et signature de l'acte de transfert → dépôt à la CF → obtention certificat de propriété au nom de la Commune → mise à jour du sommier et clôture du cas.
Administrations : CF, Cadastre, Agence Urbaine, Notaire, Conseil communal.
Délai : 6 à 12 mois. Coût : 5 000 à 15 000 DH.

**Procédure 2 — Régularisation d'occupation illégale**
Deux scénarii selon la situation :
- *Scénario A — Expulsion judiciaire* : 5 étapes — constat d'occupation (PV police administrative) → mise en demeure → saisine du Tribunal → jugement et exécution → mise à jour fiche et sommier. Délai : 3 à 18 mois.
- *Scénario B — Régularisation par convention* : établissement d'une convention d'occupation temporaire avec l'occupant, fixant durée, redevance et conditions. Délai : 1 à 3 mois.

---

### MODULE 7 — Bibliothèque Documentaire

**Interface desktop. Accessible aux 3 profils en consultation. Chef de projet pour l'upload.**

Objectif : centraliser en un point d'accès unique tous les documents de référence nécessaires à la conduite des deux missions — plans d'urbanisme, textes légaux et conventions — consultables et liables aux biens.

#### Catégorie 1 — Plans d'urbanisme
Documents attendus : SDAU Grand Casablanca, Plan d'Aménagement Sidi Bernoussi, Plan d'Aménagement Aïn Sebaâ / Hay Mohammadi, Plan d'Aménagement El Fida / Mers Sultan, Plans d'Aménagement de Zone applicables.
Formats acceptés : PDF, DWG, DXF, Shapefile, GeoTIFF.
Fonctionnalité clé : ces documents peuvent être superposés directement sur la carte SIG du Module 2.

#### Catégorie 2 — Textes légaux et circulaires
Documents attendus : loi 57-19, circulaire MI 03/12/2021, Arrêté 3710.21, Dahir 1913, loi 25-90, loi 12-90, Charte des communes 113.14.
Formats acceptés : PDF, Word.
Fonctionnalité clé : chaque texte peut être lié à des biens ou à des cas d'apurement comme base légale applicable.

#### Catégorie 3 — Conventions et accords
Documents attendus : toutes les conventions signées entre la Commune et les parties prenantes (lotisseurs, promoteurs, organismes publics, concessionnaires) ayant des implications sur le patrimoine du Lot 3.
Formats acceptés : PDF, Word.
Fonctionnalité clé : chaque convention est liée aux biens concernés, permettant d'identifier immédiatement les engagements contractuels conditionnant les procédures.

#### Formulaire d'upload
Champs à renseigner pour tout nouveau document : catégorie, titre, source/émetteur, date du document, statut (en vigueur / en révision / abrogé / référence), biens liés (optionnel), notes.

---

## 5. APPLICATION MOBILE TERRAIN

L'application mobile est une interface simplifiée de la Fiche Bien (Module 4), conçue pour les techniciens géomètres sur tablette ou smartphone lors des inspections terrain.

Fonctionnalités spécifiques à l'interface mobile :
- **GPS automatique** : capture des coordonnées Lambert X/Y et NGM à l'ouverture de chaque nouvelle fiche, sans saisie manuelle
- **Mode hors-ligne complet** : toutes les fonctionnalités de saisie disponibles sans réseau. Les fiches sont stockées localement et synchronisées automatiquement au retour en zone connectée
- **Photos géolocalisées** : chaque photo est automatiquement horodatée, géolocalisée et rattachée à la fiche du bien
- **Formulaire adapté au terrain** : seules les sections saisissables lors de la visite physique sont présentes (sections 1, 3, 5 partielle, 6, 7, 8 partielle). Les sections documentaires et foncières sont complétées en back-office
- **Soumission directe** : envoi automatique au workflow de validation (Module 5) dès la synchronisation

---

## 6. DONNÉES ET EXPORTS

### Formats de sortie
- **Sommier de consistance** : PDF bilingue FR/AR conforme Arrêté 3710.21 (القسم الأول ou القسم الثاني selon la nature du domaine)
- **Shapefiles (.shp)** : couches géospatiales des biens par catégorie, arrondissement ou statut — livrables contractuels P4
- **KML** : pour visualisation externe
- **PDF** : fiches bien individuelles, dossiers par bien
- **Excel / CSV** : exports tabulaires des données pour reporting

### Système de coordonnées
Toutes les données géospatiales sont en **Lambert Maroc** avec nivellement **NGM**. La conversion depuis les coordonnées GPS brutes (WGS84) est effectuée automatiquement par l'application mobile.

---

## 7. CONTRAINTES TECHNIQUES ET FONCTIONNELLES

- La suppression de données est **impossible** pour tous les profils — toute modification est loggée
- Le statut "dossier complet" est **calculé automatiquement** selon les documents obligatoires renseignés pour le type de bien
- La nature du domaine (public/privé) détermine **automatiquement** le modèle de sommier généré
- Les sections 6, 7 partielle et 9 sont **conditionnelles** — elles apparaissent ou disparaissent selon les valeurs saisies dans d'autres sections
- Toute fiche soumise par un technicien doit **obligatoirement passer par la validation du Chef de projet** avant intégration dans la base SIG
- Les documents de la bibliothèque de la catégorie "Plans d'urbanisme" doivent pouvoir être **superposés sur la carte SIG**
- La plateforme doit couvrir **1 700 biens** sur 18 mois — les performances doivent être adaptées à ce volume

---

## 8. CE QUE LA PLATEFORME N'EST PAS

- Ce n'est **pas** un ERP générique de gestion immobilière
- Ce n'est **pas** un logiciel SIG professionnel (pas de QGIS, pas d'ArcGIS) — c'est une interface web métier qui exploite des données géospatiales
- Il n'y a **pas** de rapport mensuel auto-généré — les rapports sont produits manuellement par le Chef de projet à partir des données disponibles sur la plateforme
- Il n'y a **pas** de validation par le Maître d'Ouvrage dans le workflow — la validation est interne au prestataire (Chef de projet uniquement)
- Il n'y a **pas** de module de valorisation financière des biens — la valeur vénale est un champ libre saisi manuellement

---

Ce document constitue la description fonctionnelle complète de la plateforme. Transmettez-le tel quel à l'IA de développement — il contient toutes les informations nécessaires pour construire le système sans ambiguïté.
