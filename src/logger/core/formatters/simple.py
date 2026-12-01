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
        root = config.steps[0] if config.steps else None

        if root:
            if root.success:
                message = f"✅ {root.name}"
                color = self.style.success.color
            else:
                message = f"❌ {root.name}"
                color = self.style.error.color

            lines.append(self.colorize(message, color, use_color))

        if config.error_message:
            for error_line in config.error_message.splitlines():
                lines.append(
                    self.colorize(
                        f"    └─-→  {error_line}",
                        self.style.error.color,
                        use_color,
                    )
                )
