import unittest

from app.models import StatutDossier, UserRole, ValidationRequest, WorkflowAction
from app.workflow import PermissionError, apply_workflow


class TestWorkflow(unittest.TestCase):
    def test_submit_only_by_technician(self):
        next_status = apply_workflow(
            StatutDossier.A_DEMARRER,
            ValidationRequest(role=UserRole.TECHNICIEN, action=WorkflowAction.SUBMIT),
        )
        self.assertEqual(next_status, StatutDossier.EN_INSPECTION)

        with self.assertRaises(PermissionError):
            apply_workflow(
                StatutDossier.A_DEMARRER,
                ValidationRequest(role=UserRole.MAITRE_OUVRAGE, action=WorkflowAction.SUBMIT),
            )

    def test_validate_only_by_project_manager(self):
        next_status = apply_workflow(
            StatutDossier.EN_INSPECTION,
            ValidationRequest(role=UserRole.CHEF_PROJET, action=WorkflowAction.VALIDATE),
        )
        self.assertEqual(next_status, StatutDossier.COMPLET)


if __name__ == "__main__":
    unittest.main()
