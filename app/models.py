from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class UserRole(str, Enum):
    MAITRE_OUVRAGE = "maitre_ouvrage"
    CHEF_PROJET = "chef_projet"
    TECHNICIEN = "technicien"


class Arrondissement(str, Enum):
    SIDI_BERNOUSSI = "Sidi Bernoussi"
    AIN_SEBAA_HAY_MOHAMMADI = "Ain Sebaa-Hay Mohammadi"
    EL_FIDA_MERS_SULTAN = "El Fida-Mers Sultan"


class DomainNature(str, Enum):
    PUBLIC = "domaine_public"
    PRIVE = "domaine_prive"


class UsageReel(str, Enum):
    VACANT = "vacant"
    USAGE_COMMUNAL = "usage_communal"
    LOUE = "loue"
    OCCUPE_ILLEGAL = "occupe_illegal"
    EN_CONSTRUCTION = "en_construction"
    ABANDONNE = "abandonne"


class StatutDossier(str, Enum):
    A_DEMARRER = "a_demarrer"
    EN_INSPECTION = "en_inspection"
    EN_COURS = "en_cours"
    COMPLET = "complet"
    TRANSMIS_MO = "transmis_mo"


@dataclass
class CollectedDocuments:
    certificat_propriete: bool = False
    plan_cadastral: bool = False
    note_urbanistique: bool = False
    plan_topographique: bool = False
    photos_geolocalisees: bool = False
    acte_acquisition: bool = False
    cahier_charges_lotissement: bool = False
    autorisation_construire: bool = False
    attestation_reception: bool = False
    contrat_occupation: bool = False


@dataclass
class OccupationTiers:
    type_occupation: Optional[str] = None
    nom_occupant: Optional[str] = None
    date_debut: Optional[str] = None
    duree_mois: Optional[int] = None
    montant_dh: Optional[float] = None
    taux_augmentation_pct: Optional[float] = None
    modalites_paiement: Optional[str] = None
    reference_sortie_domaine: Optional[str] = None


@dataclass
class AssetRecord:
    numero_enregistrement: str
    arrondissement: Arrondissement
    designation: str
    type_bien: str
    nature_domaine: DomainNature
    usage_reel: UsageReel
    est_construit: bool = False
    documents: CollectedDocuments = field(default_factory=CollectedDocuments)
    occupation_tiers: Optional[OccupationTiers] = None
    probleme_foncier: bool = False
    apurement_case_ref: Optional[str] = None
    statut_dossier: StatutDossier = StatutDossier.A_DEMARRER

    def __post_init__(self) -> None:
        if len(self.numero_enregistrement) < 3:
            raise ValueError("numero_enregistrement trop court")
        if len(self.designation) < 2:
            raise ValueError("designation trop courte")

        if self.usage_reel in {UsageReel.LOUE, UsageReel.OCCUPE_ILLEGAL} and not self.occupation_tiers:
            raise ValueError("occupation_tiers est obligatoire pour un bien loue/occupe")

        if self.probleme_foncier and not self.apurement_case_ref:
            raise ValueError("apurement_case_ref est obligatoire quand probleme_foncier=true")

    @property
    def sommier_section(self) -> str:
        return "القسم الأول" if self.nature_domaine == DomainNature.PUBLIC else "القسم الثاني"

    @property
    def dossier_complet(self) -> bool:
        mandatory = [
            self.documents.certificat_propriete,
            self.documents.plan_cadastral,
            self.documents.note_urbanistique,
            self.documents.plan_topographique,
            self.documents.photos_geolocalisees,
            self.documents.acte_acquisition,
        ]

        if "voirie" in self.type_bien.lower() or "lotissement" in self.type_bien.lower():
            mandatory.append(self.documents.cahier_charges_lotissement)
        if self.est_construit:
            mandatory.append(self.documents.autorisation_construire)
            mandatory.append(self.documents.attestation_reception)
        if self.usage_reel in {UsageReel.LOUE, UsageReel.OCCUPE_ILLEGAL}:
            mandatory.append(self.documents.contrat_occupation)

        return all(mandatory)


class WorkflowAction(str, Enum):
    SUBMIT = "submit"
    VALIDATE = "validate"
    RETURN = "return"


@dataclass
class ValidationRequest:
    role: UserRole
    action: WorkflowAction
