from logger.core.tracking.models import (
    PipelineStepDict,
    TrackedFrameDict,
)


class StepManager:
    """Gère les étapes enregistrées pendant le suivi."""

    def __init__(self) -> None:
        self.steps: list[PipelineStepDict] = []

    def add(
        self,
        function_name: str,
        parent_id: int | None,
    ) -> int:
        """Ajoute une nouvelle étape."""

        step_index: int = len(self.steps)

        step: PipelineStepDict = {
            "name": function_name,
            "success": None,
            "error": None,
            "parent_id": parent_id,
        }

        self.steps.append(step)

        return step_index

    def complete(
        self,
        state: TrackedFrameDict,
        failed: bool,
        error: str | None,
    ) -> None:
        """Finalise une étape suivie."""

        step_index: int = state["step_index"]

        self.steps[step_index] = {
            "name": state["name"],
            "success": not failed,
            "error": error if failed else None,
            "parent_id": state["parent_id"],
        }

    def get_steps(
        self,
        completed_only: bool = False,
    ) -> tuple[PipelineStepDict, ...]:
        """Retourne les étapes enregistrées."""

        steps: list[PipelineStepDict] = self.steps

        if completed_only:
            steps = [step for step in steps if step["success"] is not None]

        return tuple(steps)
