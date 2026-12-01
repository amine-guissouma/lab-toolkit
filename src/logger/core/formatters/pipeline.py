from logger.core.config import LogConfig, PipelineStep

from .base import BaseFormatter


class PipelineFormatter(BaseFormatter):
    """Affichage chronologique des appels de fonctions."""

    def format_process(
        self,
        config: LogConfig,
        lines: list[str],
        use_color: bool,
    ) -> None:
        for index, step in enumerate(config.steps):
            prefix = "      " if index == 0 else "      |"

            lines.append(self.colorize(prefix, self.style.purple, use_color))

            lines.append(self._format_step_status(step, use_color))

            lines.extend(self._format_step_error(step, use_color))

        if config.error_message and not any(step.error for step in config.steps):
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
        if step.success:
            prefix = "    ✅ SUCCESS →"
            color = self.style.success.color
        else:
            prefix = "    ❌ ERROR  x"
            color = self.style.error.color

        return self.colorize(f"{prefix} {step.name}", color, use_color)

    def _format_step_error(
        self,
        step: PipelineStep,
        use_color: bool,
        prefix: str = "          └─-→ ",
    ) -> list[str]:
        if not step.error:
            return []

        return [
            self.colorize(
                f"{prefix}{line}",
                self.style.error.color,
                use_color,
            )
            for line in step.error.splitlines()
        ]
