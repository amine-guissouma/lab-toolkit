from dataclasses import dataclass
from types import FrameType

from logger.core.tracking.models import StepStatus


@dataclass
class ExceptionState:
    exception: BaseException
    handled: bool = False
    is_origin: bool = False


class ExceptionManager:
    """Suit les exceptions et identifie leur frame d'origine."""

    def __init__(self) -> None:
        self.exceptions: dict[int, ExceptionState] = {}

        # Associe chaque exception à sa première frame d'origine.
        # La référence à l'exception évite les collisions d'identifiants.
        self.origins: dict[int, tuple[BaseException, int]] = {}

    def record(
        self,
        frame: FrameType,
        exception: BaseException,
    ) -> None:
        """Enregistre une exception et identifie son origine."""

        exception_id = id(exception)
        origin = self.origins.get(exception_id)

        if origin is None or origin[0] is not exception:
            self.origins[exception_id] = (exception, id(frame))
            is_origin = True
        else:
            is_origin = origin[1] == id(frame)

        self.exceptions[id(frame)] = ExceptionState(
            exception=exception,
            is_origin=is_origin,
        )

    def mark_handled(self, frame: FrameType) -> None:
        """Signale une reprise d'exécution après une exception."""

        state = self.exceptions.get(id(frame))

        if state is not None:
            state.handled = True

    def complete(
        self,
        frame: FrameType,
    ) -> tuple[StepStatus, str | None, bool]:
        """Détermine le statut final et l'origine de la frame."""

        state = self.exceptions.pop(id(frame), None)

        if state is None:
            return StepStatus.SUCCESS, None, False

        status = StepStatus.INFO if state.handled else StepStatus.ERROR

        # Le message n'est conservé que sur la frame d'origine.
        error = str(state.exception) if state.is_origin else None

        return status, error, state.is_origin

    def clear(self) -> None:
        """Réinitialise les exceptions suivies."""

        self.exceptions.clear()
        self.origins.clear()
