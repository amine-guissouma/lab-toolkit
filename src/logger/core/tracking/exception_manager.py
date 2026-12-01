from types import FrameType


class ExceptionManager:
    """Gère les exceptions rencontrées pendant le suivi."""

    def __init__(self) -> None:
        self.original_exception: BaseException | None = None

        self.original_exception_frame: FrameType | None = None

    def record(
        self,
        frame: FrameType,
        exception: BaseException,
    ) -> None:
        """Enregistre la première origine d'une exception."""

        if self.original_exception is not None:
            return

        self.original_exception = exception
        self.original_exception_frame = frame

    def is_origin(self, frame: FrameType) -> bool:
        """Vérifie si la frame est à l'origine de l'exception."""

        return (
            self.original_exception is not None
            and frame is self.original_exception_frame
        )

    def get_error(self) -> str | None:
        """Retourne le message de la première exception."""

        if self.original_exception is None:
            return None

        return str(self.original_exception)
