from logger.core.tracking.models import (
    PipelineStepDict,
    StepStatus,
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

        step_index = len(self.steps)

        self.steps.append(
            {
                "name": function_name,
                "status": None,
                "error": None,
                "parent_id": parent_id,
                "is_origin": False,
            }
        )

        return step_index

    def complete(
        self,
        state: TrackedFrameDict,
        status: StepStatus,
        error: str | None,
        is_origin: bool,
    ) -> None:
        """Finalise une étape suivie."""

        step_index = state["step_index"]

        self.steps[step_index] = {
            "name": state["name"],
            "status": status,
            "error": error,
            "parent_id": state["parent_id"],
            "is_origin": is_origin,
        }

    def get_steps(
        self,
        completed_only: bool = False,
    ) -> tuple[PipelineStepDict, ...]:
        """Retourne les étapes enregistrées."""

        if completed_only:
            steps = [step for step in self.steps if step["status"] is not None]
        else:
            steps = self.steps

        return tuple(steps)
