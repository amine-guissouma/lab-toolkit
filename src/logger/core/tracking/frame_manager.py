from types import FrameType

from logger.core.tracking.models import TrackedFrameDict


class FrameManager:
    """Gère les frames suivies et leurs relations hiérarchiques."""

    def __init__(
        self,
        root_frame: FrameType | None = None,
    ) -> None:
        self.root_frame: FrameType | None = root_frame

        self.tracked_frames: dict[int, TrackedFrameDict] = {}

    def get_parent_id(self, frame: FrameType) -> int | None:
        """Recherche le parent suivi le plus proche."""

        parent: FrameType | None = frame.f_back

        while parent is not None:
            state: TrackedFrameDict | None = self.tracked_frames.get(id(parent))

            if state is not None:
                return state["step_index"]

            if parent is self.root_frame:
                break

            parent = parent.f_back

        return None

    def add(
        self,
        frame: FrameType,
        function_name: str,
        step_index: int,
        parent_id: int | None,
    ) -> None:
        """Enregistre une frame suivie."""

        state: TrackedFrameDict = {
            "name": function_name,
            "step_index": step_index,
            "parent_id": parent_id,
        }

        self.tracked_frames[id(frame)] = state

    def get(self, frame: FrameType) -> TrackedFrameDict | None:
        """Retourne les informations d'une frame suivie."""

        return self.tracked_frames.get(id(frame))

    def remove(self, frame: FrameType) -> None:
        """Supprime une frame suivie."""

        self.tracked_frames.pop(id(frame), None)

    def is_tracked(self, frame: FrameType) -> bool:
        """Vérifie si une frame est suivie."""

        return id(frame) in self.tracked_frames
