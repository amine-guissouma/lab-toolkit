import sys
from functools import wraps
from pathlib import Path

from .config import LogConfig, PipelineStep
from .exceptions import LogConfigurationError
from .logger import log
from .models.pipeline_result import PipelineResult
from .tracking.tracker import FunctionTracker
from .validation.validation import validate_configuration


def _get_steps(tracker) -> tuple[PipelineStep, ...]:
    """Retourne les étapes terminées du pipeline."""

    return tuple(
        PipelineStep(**step) for step in tracker.get_steps(completed_only=True)
    )


def _display_success(action, target, result, tracker, display_mode):
    """Affiche le rapport de succès."""

    details = result.display

    log.success(
        LogConfig(
            project=Path.cwd().name,
            action=action,
            target=target,
            details=details,
            steps=_get_steps(tracker),
            display_mode=display_mode,
        )
    )


def _display_error(action, target, tracker, error, display_mode):
    """Affiche le rapport d'erreur."""

    log.error(
        LogConfig(
            project=Path.cwd().name,
            action=action,
            target=target,
            steps=_get_steps(tracker),
            display_mode=display_mode,
            error_message=str(error),
        )
    )


def log_pipeline(
    action=None,
    target=None,
    included_modules=None,
    excluded_modules=None,
    internal_exceptions=None,
    display_mode="simple",
):
    """Décorateur générique de suivi et de journalisation."""

    validate_configuration(
        action,
        excluded_modules,
        included_modules,
        internal_exceptions,
        target,
        display_mode,
    )

    def decorator(func):

        if not callable(func):
            raise LogConfigurationError("'log_pipeline' doit décorer une fonction.")

        @wraps(func)
        def wrapper(*args, **kwargs):

            tracker = FunctionTracker(
                root_frame=sys._getframe(),
                included_modules=included_modules,
                excluded_modules=excluded_modules,
            )

            try:
                tracker.start()

                result = func(*args, **kwargs)

                tracker.stop()
                if not isinstance(result, PipelineResult):
                    raise LogConfigurationError(
                        f"Le pipeline '{func.__name__}' doit retourner "
                        "une instance de PipelineResult."
                    )

                _display_success(
                    action,
                    target,
                    result,
                    tracker,
                    display_mode,
                )

                return result.output

            except internal_exceptions as exc:
                tracker.stop()

                _display_error(
                    action,
                    target,
                    tracker,
                    exc,
                    display_mode,
                )

                raise

            finally:
                tracker.stop()

        return wrapper

    return decorator
