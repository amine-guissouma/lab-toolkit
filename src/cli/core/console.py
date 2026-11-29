import sys


def configure_console_encoding(encoding: str = "utf-8") -> None:
    """Configure l'encodage des sorties standard de la console.

    Cette configuration permet notamment d'éviter les erreurs
    UnicodeEncodeError lors de l'affichage de caractères non pris
    en charge par l'encodage initial de la console.
    """
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding=encoding, errors="replace")
