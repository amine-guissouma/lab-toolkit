from functools import wraps

from cli.core.exception import CliConfigurationError


def validate_internal_exceptions(internal_exceptions):
    """Vérifie que les exceptions internes sont des classes d'exception."""
    if internal_exceptions is None:
        raise CliConfigurationError(
            "Le paramètre 'internal_exceptions' doit être renseigné "
            "avec une ou plusieurs classes d'exception."
        )

    if isinstance(internal_exceptions, type):
        internal_exceptions = (internal_exceptions,)

    if not isinstance(internal_exceptions, tuple) or not internal_exceptions:
        raise CliConfigurationError(
            "'internal_exceptions' doit contenir des classes d'exception."
        )

    if not all(
        isinstance(error, type) and issubclass(error, Exception)
        for error in internal_exceptions
    ):
        raise CliConfigurationError(
            "'internal_exceptions' doit contenir des classes d'exception."
        )


def handle_errors(internal_exceptions=None):
    """
    Gère les erreurs et conserve le résultat de la commande CLI.

    Retourne :
        Le résultat de la commande si elle réussit.
        1 si une exception gérée survient.
    """

    validate_internal_exceptions(internal_exceptions)

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                return 0 if result is None else result

            except internal_exceptions:
                return 1

        return wrapper

    return decorator
