from __future__ import annotations

from dataclasses import dataclass, field

from app.models import AssetRecord, StatutDossier, ValidationRequest
from app.workflow import PermissionError, apply_workflow


@dataclass
class AssetRegistry:
    assets: dict[str, AssetRecord] = field(default_factory=dict)

    def health(self) -> dict[str, str]:
        return {"status": "ok"}

    def create_asset(self, asset: AssetRecord) -> AssetRecord:
        if asset.numero_enregistrement in self.assets:
            raise ValueError("Asset already exists")
        if asset.dossier_complet:
            asset.statut_dossier = StatutDossier.COMPLET
        self.assets[asset.numero_enregistrement] = asset
        return asset

    def get_asset(self, asset_id: str) -> AssetRecord:
        if asset_id not in self.assets:
            raise KeyError("Asset not found")
        return self.assets[asset_id]

    def update_workflow(self, asset_id: str, request: ValidationRequest) -> AssetRecord:
        asset = self.get_asset(asset_id)
        try:
            asset.statut_dossier = apply_workflow(asset.statut_dossier, request)
        except PermissionError as err:
            raise PermissionError(str(err)) from err
        self.assets[asset_id] = asset
        return asset
