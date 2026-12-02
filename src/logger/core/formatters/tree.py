from logger.core.config import LogConfig, PipelineStep, StepStatus

from .base import BaseFormatter


class TreeFormatter(BaseFormatter):
    """Affichage hiérarchique des appels de fonctions."""

    def format_process(
        self,
        config: LogConfig,
        lines: list[str],
        use_color: bool,
    ) -> None:
        if not config.steps:
            return

        steps_by_parent: dict[
            int | None,
            list[tuple[int, PipelineStep]],
        ] = {}

        for index, step in enumerate(config.steps):
            steps_by_parent.setdefault(
                step.parent_id,
                [],
            ).append((index, step))

        roots = steps_by_parent.get(None, [])

        for root_index, root in roots:
            self._format_node(
                root_index,
                root,
                steps_by_parent,
                lines,
                use_color,
                prefix="",
                is_last=True,
            )

    def _format_node(
        self,
        node_index: int,
        step: PipelineStep,
        steps_by_parent: dict[
            int | None,
            list[tuple[int, PipelineStep]],
        ],
        lines: list[str],
        use_color: bool,
        prefix: str,
        is_last: bool,
    ) -> None:

        if prefix:
            connector = "└─-→ " if is_last else "├─-→ "
            continuation = "    " if is_last else "│   "
        else:
            connector = ""
            continuation = "    "

        styles = {
            StepStatus.SUCCESS: ("✅", self.style.success.color),
            StepStatus.INFO: ("ℹ️", self.style.info.color),
            StepStatus.ERROR: ("❌", self.style.error.color),
        }

        icon, color = styles[step.status]

        lines.append(self.colorize(f"{prefix}│", color, use_color))

        lines.append(
            self.colorize(
                f"{prefix}{connector}{icon} {step.name}",
                color,
                use_color,
            )
        )

        if step.error:
            error_color = (
                self.style.info.color
                if step.status == StepStatus.INFO
                else self.style.error.color
            )

            for error_line in step.error.splitlines():
                lines.append(
                    self.colorize(
                        f"{prefix}{continuation}└─-x {error_line}",
                        error_color,
                        use_color,
                    )
                )

        children = steps_by_parent.get(node_index, [])

        for child_position, (child_index, child) in enumerate(children):
            self._format_node(
                child_index,
                child,
                steps_by_parent,
                lines,
                use_color,
                prefix=f"{prefix}{continuation}",
                is_last=child_position == len(children) - 1,
            )
