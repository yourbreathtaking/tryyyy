# SIG Patrimoine Communal (Starter)

Démarrage du noyau métier pour la plateforme SIG patrimoine communal décrite dans `docs/DESCRIPTION_PLATEFORME_SIG.md`.

## Fonctionnel implémenté (MVP)

- Modèle de données `AssetRecord` aligné sur les contraintes de la fiche bien (sections conditionnelles, statut dossier, nature de domaine).
- Calcul automatique de `dossier_complet` selon les documents obligatoires.
- Mapping automatique de la section du sommier (`القسم الأول` / `القسم الثاني`).
- Règles de workflow: soumission par technicien, validation/retour par chef de projet.
- Registre applicatif en mémoire (`AssetRegistry`) pour créer/consulter une fiche et appliquer le workflow.

## Exécuter les tests

```bash
python -m unittest discover -s tests -v
```
