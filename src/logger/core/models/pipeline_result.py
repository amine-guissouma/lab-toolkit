from dataclasses import dataclass
from typing import Any


@dataclass
class PipelineResult:
    """Contient les informations d'affichage et le résultat d'un pipeline."""

    display: dict
    output: Any = None
