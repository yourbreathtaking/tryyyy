import unittest

from app.models import (
    Arrondissement,
    AssetRecord,
    CollectedDocuments,
    DomainNature,
    OccupationTiers,
    UsageReel,
)


class TestAssetModel(unittest.TestCase):
    def base_documents(self):
        return CollectedDocuments(
            certificat_propriete=True,
            plan_cadastral=True,
            note_urbanistique=True,
            plan_topographique=True,
            photos_geolocalisees=True,
            acte_acquisition=True,
        )

    def test_sommier_section_mapping(self):
        asset = AssetRecord(
            numero_enregistrement="BI-001",
            arrondissement=Arrondissement.SIDI_BERNOUSSI,
            designation="Terrain test",
            type_bien="terrain nu",
            nature_domaine=DomainNature.PUBLIC,
            usage_reel=UsageReel.VACANT,
            documents=self.base_documents(),
        )
        self.assertEqual(asset.sommier_section, "القسم الأول")

    def test_occupation_required_for_loue(self):
        with self.assertRaises(ValueError):
            AssetRecord(
                numero_enregistrement="BI-002",
                arrondissement=Arrondissement.SIDI_BERNOUSSI,
                designation="Terrain loue",
                type_bien="terrain nu",
                nature_domaine=DomainNature.PRIVE,
                usage_reel=UsageReel.LOUE,
                documents=self.base_documents(),
            )

    def test_dossier_complet_with_built_asset_requirements(self):
        docs = self.base_documents()
        docs.autorisation_construire = True
        docs.attestation_reception = True

        asset = AssetRecord(
            numero_enregistrement="BI-003",
            arrondissement=Arrondissement.EL_FIDA_MERS_SULTAN,
            designation="Batiment",
            type_bien="bâtiment",
            nature_domaine=DomainNature.PRIVE,
            usage_reel=UsageReel.USAGE_COMMUNAL,
            est_construit=True,
            documents=docs,
        )

        self.assertTrue(asset.dossier_complet)

    def test_loue_requires_contract_document(self):
        docs = self.base_documents()
        asset = AssetRecord(
            numero_enregistrement="BI-004",
            arrondissement=Arrondissement.AIN_SEBAA_HAY_MOHAMMADI,
            designation="Local loue",
            type_bien="bâtiment",
            nature_domaine=DomainNature.PRIVE,
            usage_reel=UsageReel.LOUE,
            documents=docs,
            occupation_tiers=OccupationTiers(type_occupation="location", nom_occupant="X"),
        )
        self.assertFalse(asset.dossier_complet)

        docs.contrat_occupation = True
        asset2 = AssetRecord(
            numero_enregistrement="BI-005",
            arrondissement=Arrondissement.AIN_SEBAA_HAY_MOHAMMADI,
            designation="Local loue 2",
            type_bien="bâtiment",
            nature_domaine=DomainNature.PRIVE,
            usage_reel=UsageReel.LOUE,
            documents=docs,
            occupation_tiers=OccupationTiers(type_occupation="location", nom_occupant="X"),
        )
        self.assertTrue(asset2.dossier_complet)


if __name__ == "__main__":
    unittest.main()
