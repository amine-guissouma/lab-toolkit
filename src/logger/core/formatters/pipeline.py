from logger.core.config import PipelineStep, StepStatus

from ... import LogConfig
from .base import BaseFormatter


class PipelineFormatter(BaseFormatter):
    """Affichage chronologique des appels de fonctions."""

    def format_process(
        self,
        config: LogConfig,
        lines: list[str],
        use_color: bool,
    ) -> None:
        prefix = "   │"

        for step in config.steps:
            # tiret avant étape
            lines.append(self.colorize(prefix, self.style.purple, use_color))
            # étape
            lines.append(self._format_step_status(step, use_color))
            # erreur
            lines.extend(
                self._format_step_error(
                    step,
                    use_color,
                )
            )

        # tiret  de fin
        if not config.error_message:
            lines.append(self.colorize(prefix, self.style.purple, use_color))

        self.default_message(config, lines, use_color)

    def default_message(self, config: LogConfig, lines: list[str], use_color: bool):
        # Message de secours si aucune étape d'origine ne le contient.
        if config.error_message and not any(
            step.is_origin and step.error for step in config.steps
        ):
            lines.append(
                self.colorize(
                    f"         └─-→ {config.error_message}",
                    self.style.error.color,
                    use_color,
                )
            )

    def _format_step_status(
        self,
        step: PipelineStep,
        use_color: bool,
    ) -> str:
        styles = {
            StepStatus.SUCCESS: (
                "   ✅─-→",
                self.style.success.color,
            ),
            StepStatus.INFO: (
                "  ℹ️ ─x→",
                self.style.info.color,
            ),
            StepStatus.ERROR: (
                "   ❌─-x",
                self.style.error.color,
            ),
        }

        prefix, color = styles[step.status]

        return self.colorize(
            f"{prefix} {step.name}",
            color,
            use_color,
        )

    def _format_step_error(
        self,
        step: PipelineStep,
        use_color: bool,
    ) -> list[str]:
        prefix: str = "   │        "

        if not step.is_origin or not step.error:
            return []

        color = (
            self.style.info.color
            if step.status == StepStatus.INFO
            else self.style.error.color
        )

        splitlines = step.error.splitlines()

        lines = self.format_error(color, prefix, splitlines, use_color)

        return lines
