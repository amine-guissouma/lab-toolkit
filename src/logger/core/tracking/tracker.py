import sys
from types import FrameType
from typing import Any

from logger.core.tracking.exception_manager import ExceptionManager
from logger.core.tracking.filters import (
    is_excluded_function,
    is_excluded_module,
    is_included_module,
    is_logger_module,
    is_root_call,
    is_root_frame,
)
from logger.core.tracking.frame_manager import FrameManager
from logger.core.tracking.keys import TraceEvent
from logger.core.tracking.models import (
    DEFAULT_EXCLUDED_FUNCTIONS,
    PipelineStepDict,
)
from logger.core.tracking.step_manager import StepManager


class FunctionTracker:
    """Suit les fonctions exécutées et leurs relations hiérarchiques."""

    def __init__(
        self,
        root_frame: FrameType | None = None,
        included_modules: tuple[str, ...] = (),
        excluded_modules: tuple[str, ...] = (),
        excluded_functions: set[str] | None = None,
    ) -> None:
        self.root_frame: FrameType | None = root_frame

        self.included_modules: tuple[str, ...] = tuple(included_modules or ())

        self.excluded_modules: tuple[str, ...] = tuple(excluded_modules or ())

        self.excluded_functions: set[str] = (
            set(excluded_functions)
            if excluded_functions is not None
            else DEFAULT_EXCLUDED_FUNCTIONS.copy()
        )

        self.frame_manager = FrameManager(root_frame)
        self.step_manager = StepManager()
        self.exception_manager = ExceptionManager()

        self.previous_trace: Any = None

    @property
    def steps(self) -> list[PipelineStepDict]:
        """Expose les étapes enregistrées."""

        return self.step_manager.steps

    def should_track(self, frame: FrameType) -> bool:
        """Détermine si une fonction doit être suivie."""

        module: str = frame.f_globals.get("__name__", "")
        function_name: str = frame.f_code.co_name

        # Exclure les fonctions internes du logger.
        if is_logger_module(module):
            return False

        # Toujours exclure la frame racine.
        if is_root_frame(frame, self.root_frame):
            return False

        # Toujours suivre la fonction appelée par le décorateur.
        if is_root_call(frame, self.root_frame):
            return True

        # Vérifier les modules autorisés.
        if not is_included_module(module, self.included_modules):
            return False

        # Vérifier les modules exclus.
        if is_excluded_module(module, self.excluded_modules):
            return False

        # Vérifier les fonctions exclues.
        return not is_excluded_function(
            function_name,
            self.excluded_functions,
        )

    def trace_call(self, frame: FrameType) -> None:
        """Enregistre l'appel d'une fonction."""

        if not self.should_track(frame):
            return

        function_name: str = frame.f_code.co_name

        parent_id: int | None = self.frame_manager.get_parent_id(frame)

        step_index: int = self.step_manager.add(
            function_name,
            parent_id,
        )

        self.frame_manager.add(
            frame,
            function_name,
            step_index,
            parent_id,
        )

    def trace_exception(
        self,
        frame: FrameType,
        exception: BaseException,
    ) -> None:
        """Enregistre une exception."""

        self.exception_manager.record(frame, exception)

    def trace_line(self, frame: FrameType) -> None:
        """Observe la reprise d'exécution après une exception."""

        self.exception_manager.mark_handled(frame)

    def trace_return(self, frame: FrameType) -> None:
        """Finalise une fonction suivie."""

        state = self.frame_manager.get(frame)

        if state is None:
            return

        status, error, is_origin = self.exception_manager.complete(frame)

        self.step_manager.complete(
            state=state,
            status=status,
            error=error,
            is_origin=is_origin,
        )

        self.frame_manager.remove(frame)

    def trace(
        self,
        frame: FrameType,
        event: str,
        arg: Any,
    ) -> Any:
        """Point d'entrée du traceur Python."""

        if event == TraceEvent.CALL:
            self.trace_call(frame)

        elif event == TraceEvent.EXCEPTION:
            if self.frame_manager.is_tracked(frame):
                exception: BaseException = arg[1]
                self.trace_exception(frame, exception)

        elif event == TraceEvent.LINE:
            if self.frame_manager.is_tracked(frame):
                self.trace_line(frame)

        elif event == TraceEvent.RETURN:
            self.trace_return(frame)

        return self.trace

    def get_steps(
        self,
        completed_only: bool = False,
    ) -> tuple[PipelineStepDict, ...]:
        """Retourne les étapes enregistrées."""

        return self.step_manager.get_steps(completed_only)

    def start(self) -> None:
        """Active le suivi."""

        if self.previous_trace is not None:
            raise RuntimeError("Le tracker est déjà démarré.")

        self.previous_trace = sys.gettrace()
        sys.settrace(self.trace)

    def stop(self) -> None:
        """Arrête le suivi et restaure le traceur précédent."""

        if self.previous_trace is None:
            return

        sys.settrace(self.previous_trace)
        self.previous_trace = None
