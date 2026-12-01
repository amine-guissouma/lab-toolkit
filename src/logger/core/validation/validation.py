from enum import Enum

from logger.core.exceptions import LogConfigurationError


class DisplayMode(Enum):
    """Définit les modes d'affichage disponibles."""

    SIMPLE = "simple"
    PIPELINE = "pipeline"
    TREE = "tree"


def validate_action(action):
    """Vérifie que action est une chaîne non vide."""

    if action is None or not isinstance(action, str) or not action.strip():
        raise LogConfigurationError(
            "Le paramètre 'action' doit être une chaîne non vide."
        )


def validate_target(target):
    """Vérifie que target est une chaîne non vide."""

    if target is None or not isinstance(target, str) or not target.strip():
        raise LogConfigurationError(
            "Le paramètre 'target' doit être une chaîne non vide."
        )


def validate_included_modules(included_modules):
    """Vérifie les modules inclus."""

    if included_modules is None or not all(
        isinstance(module, str) and module.strip() for module in included_modules
    ):
        raise LogConfigurationError(
            "'included_modules' doit contenir des noms de modules."
        )


def validate_excluded_modules(excluded_modules):
    """Vérifie les modules exclus."""

    if excluded_modules is None or not all(
        isinstance(module, str) and module.strip() for module in excluded_modules
    ):
        raise LogConfigurationError(
            "'excluded_modules' doit contenir des noms de modules."
        )


def validate_internal_exceptions(internal_exceptions):
    """Vérifie les exceptions internes."""

    if internal_exceptions is None:
        raise LogConfigurationError(
            "Le paramètre 'internal_exceptions' doit être renseigné "
            "avec une ou plusieurs classes d'exception."
        )

    if isinstance(internal_exceptions, type):
        internal_exceptions = (internal_exceptions,)

    if not isinstance(internal_exceptions, tuple) or not internal_exceptions:
        raise LogConfigurationError(
            "'internal_exceptions' doit contenir des classes d'exception."
        )

    if not all(
        isinstance(error, type) and issubclass(error, Exception)
        for error in internal_exceptions
    ):
        raise LogConfigurationError(
            "'internal_exceptions' doit contenir des classes d'exception."
        )


def validate_display_mode(display_mode) -> DisplayMode:
    """Vérifie et normalise le mode d'affichage."""

    if isinstance(display_mode, DisplayMode):
        return display_mode

    if isinstance(display_mode, str):
        try:
            return DisplayMode(display_mode)
        except ValueError:
            pass

    accepted_modes = ", ".join(mode.value for mode in DisplayMode)

    raise LogConfigurationError(
        f"Mode d'affichage invalide : {display_mode}. "
        f"Modes acceptés : {accepted_modes}."
    )


def validate_configuration(
    action,
    excluded_modules,
    included_modules,
    internal_exceptions,
    target,
    display_mode="pipeline",
):
    """Valide l'ensemble des paramètres."""

    validate_action(action)
    validate_target(target)
    validate_excluded_modules(excluded_modules)
    validate_included_modules(included_modules)
    validate_internal_exceptions(internal_exceptions)
    return validate_display_mode(display_mode)
