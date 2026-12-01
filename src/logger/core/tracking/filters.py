from types import FrameType


def is_logger_module(module: str) -> bool:
    """Vérifie si la fonction appartient au package logger."""

    return module == "logger" or module.startswith("logger.")


def is_root_frame(frame: FrameType, root_frame: FrameType | None) -> bool:
    """Vérifie si la frame correspond à la racine du suivi."""

    return frame is root_frame


def is_root_call(frame: FrameType, root_frame: FrameType | None) -> bool:
    """Vérifie si la fonction est directement appelée par le décorateur."""

    return frame.f_back is root_frame


def is_included_module(
    module: str,
    included_modules: tuple[str, ...],
) -> bool:
    """Vérifie si le module appartient aux modules autorisés."""

    return not included_modules or any(
        module.startswith(prefix) for prefix in included_modules
    )


def is_excluded_module(
    module: str,
    excluded_modules: tuple[str, ...],
) -> bool:
    """Vérifie si le module appartient aux modules exclus."""

    return any(module.startswith(prefix) for prefix in excluded_modules)


def is_excluded_function(
    function_name: str,
    excluded_functions: set[str],
) -> bool:
    """Vérifie si le nom de fonction est exclu."""

    return function_name in excluded_functions
