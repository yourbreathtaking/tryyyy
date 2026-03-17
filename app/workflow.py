from app.models import StatutDossier, UserRole, ValidationRequest, WorkflowAction


class PermissionError(Exception):
    pass


def apply_workflow(statut: StatutDossier, req: ValidationRequest) -> StatutDossier:
    if req.action == WorkflowAction.SUBMIT:
        if req.role != UserRole.TECHNICIEN:
            raise PermissionError("Seul le technicien peut soumettre une fiche.")
        return StatutDossier.EN_INSPECTION

    if req.action == WorkflowAction.VALIDATE:
        if req.role != UserRole.CHEF_PROJET:
            raise PermissionError("Seul le chef de projet peut valider une fiche.")
        return StatutDossier.COMPLET

    if req.action == WorkflowAction.RETURN:
        if req.role != UserRole.CHEF_PROJET:
            raise PermissionError("Seul le chef de projet peut retourner une fiche.")
        return StatutDossier.EN_COURS

    return statut
