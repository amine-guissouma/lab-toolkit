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
            for error_line in config.error_message.splitlines():
                lines.append(
                    self.colorize(
                        f"   └─-→  {error_line}",
                        self.style.error.color,
                        use_color,
                    )
                )
