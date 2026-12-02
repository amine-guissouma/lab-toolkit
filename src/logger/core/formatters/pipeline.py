from logger.core.config import LogConfig, PipelineStep, StepStatus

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
        styles = {
            StepStatus.SUCCESS: (
                "    ✅ SUCCESS →",
                self.style.success.color,
            ),
            StepStatus.INFO: (
                "    ℹ️ INFO    →",
                self.style.info.color,
            ),
            StepStatus.ERROR: (
                "    ❌ ERROR   x",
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
        prefix: str = "          └─-→ ",
    ) -> list[str]:
        if not step.error:
            return []

        color = (
            self.style.info.color
            if step.status == StepStatus.INFO
            else self.style.error.color
        )

        return [
            self.colorize(
                f"{prefix}{line}",
                color,
                use_color,
            )
            for line in step.error.splitlines()
        ]
