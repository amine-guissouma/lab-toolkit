from logger.core.config import LogConfig, StepStatus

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
            styles = {
                StepStatus.SUCCESS: ("✅", self.style.success.color),
                StepStatus.INFO: ("ℹ️", self.style.info.color),
                StepStatus.ERROR: ("❌", self.style.error.color),
            }

            icon, color = styles[root.status]

            lines.append(
                self.colorize(
                    f"{icon} {root.name}",
                    color,
                    use_color,
                )
            )

        if config.error_message:
            for error_line in config.error_message.splitlines():
                lines.append(
                    self.colorize(
                        f"    └─-→  {error_line}",
                        self.style.error.color,
                        use_color,
                    )
                )
