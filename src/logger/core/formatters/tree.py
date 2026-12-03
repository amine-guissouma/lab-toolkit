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

        main_line = "   │"
        main_line_stape = "   ◆"
        if prefix:
            connector = "└-→" if is_last else "├-→"
            continuation = "    " if is_last else "│   "
        else:
            connector = "-> "
            continuation = "    "

        styles = {
            StepStatus.SUCCESS: (" ✅", self.style.success.color),
            StepStatus.INFO: ("ℹ️ ", self.style.info.color),
            StepStatus.ERROR: (" ❌", self.style.error.color),
        }

        icon, color = styles[step.status]
        # ligne directrice ,
        if node_index != 0:
            lines.append(
                self.colorize(
                    f"{main_line}{prefix}│",
                    color,
                    use_color,
                )
            )

        # ligne étape
        line = f"{main_line_stape}{prefix}{connector}{icon} {step.name}"
        lines.append(
            self.colorize(
                line,
                color,
                use_color,
            )
        )

        # Le message n'est affiché que sur la fonction d'origine.
        if step.is_origin and step.error:
            error_color = (
                self.style.info.color
                if step.status == StepStatus.INFO
                else self.style.error.color
            )

            splitlines = step.error.splitlines()
            prefixx = f"{main_line}{prefix}{continuation}"

            lines.extend(
                self.format_error(
                    error_color,
                    prefixx,
                    splitlines,
                    use_color,
                    step.status == StepStatus.INFO,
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
