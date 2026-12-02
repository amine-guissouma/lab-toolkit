from dataclasses import dataclass
from types import FrameType

from logger.core.config import StepStatus


@dataclass
class ExceptionState:
    exception: BaseException
    handled: bool = False


class ExceptionManager:
    """Suit les exceptions et leur propagation dans les frames."""

    def __init__(self) -> None:
        self.exceptions: dict[int, ExceptionState] = {}

    def record(
        self,
        frame: FrameType,
        exception: BaseException,
    ) -> None:
        """Enregistre une exception dans la frame concernée."""

        self.exceptions[id(frame)] = ExceptionState(
            exception=exception,
        )

    def mark_handled(self, frame: FrameType) -> None:
        """Signale une reprise d'exécution après une exception."""

        state = self.exceptions.get(id(frame))

        if state is not None:
            state.handled = True

    def complete(
        self,
        frame: FrameType,
    ) -> tuple[StepStatus, str | None]:
        """Détermine le statut final de la frame."""

        state = self.exceptions.pop(id(frame), None)

        if state is None:
            return StepStatus.SUCCESS, None

        if state.handled:
            return StepStatus.INFO, str(state.exception)

        return StepStatus.ERROR, str(state.exception)

    def clear(self) -> None:
        """Réinitialise les exceptions suivies."""

        self.exceptions.clear()
