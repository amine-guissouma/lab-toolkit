from logger.core.config import LogConfig

from .base import BaseFormatter


class SimpleFormatter(BaseFormatter):
    """Affichage synthétique du résultat."""

    def format_process(
        self,
        config: LogConfig,
        lines: list[str],
        use_color: bool,
    ) -> None:
        if config.error_message:
            splitlines = config.error_message.splitlines()
            prefix = "   "
            color = self.style.error.color

            lines.extend(self.format_error(color, prefix, splitlines, use_color))
