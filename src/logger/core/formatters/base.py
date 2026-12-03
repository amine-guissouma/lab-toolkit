from collections.abc import Mapping
from datetime import datetime
from pathlib import Path

from logger.core.config import LogConfig
from logger.core.styling.styles import LogStyle


class BaseFormatter:
    """Fonctions communes aux différents formats d'affichage."""

    def __init__(self, style: LogStyle | None = None):
        self.style = style or LogStyle()

    def colorize(self, text: str, color: str, enabled: bool) -> str:
        if not enabled:
            return text

        return f"{color}{text}{self.style.reset}"

    def format_header(self, config: LogConfig, use_color: bool) -> list[str]:
        timestamp = config.timestamp or datetime.now()
        timestamp_d = timestamp.strftime("%Y %m %d")
        timestamp_h = timestamp.strftime("%H:%M.%Ss")

        laboratory = config.project or Path.cwd().name
        size = len(laboratory)
        size_time_d = len(timestamp_d)
        size_time_h = len(timestamp_h)

        # fmt: off
        header_u = f"      ╭-{size * '─'}-╮                 ╭-{size_time_d *'─'}-┬-{size_time_h *'─'}-╮"
        header_m = f"◆←-──-◆ {laboratory} ◆-───────────────-◆ {timestamp_d     } ◆ {timestamp_h     } ◆─-→"
        header_d = f"      ╰-{size * '─'}-╯                 ╰-{size_time_d *'─'}-^-{size_time_h *'─'}-╯"
        # fmt: on

        return [
            self.colorize(header_u, self.style.header_color, use_color),
            self.colorize(header_m, self.style.header_color, use_color),
            self.colorize(header_d, self.style.header_color, use_color),
            "",
        ]

    def format_status(
        self,
        level: str,
        config: LogConfig,
        use_color: bool,
    ) -> list[str]:

        level = level.upper()
        level_style = self.style.get_level_style(level)

        # mise en forme
        # fmt: off
        s_text = f"┌{  (len(level) + 2) * "─"   }┐"
        m_text = f"│ {   level                 } │"
        b_text = f"└──┬{(len(level) + -1) * "─" }┘"

        # mise en couleur
        start = self.colorize( s_text, level_style.color, use_color,)
        status = self.colorize( m_text, level_style.color, use_color,)
        end = self.colorize( b_text, level_style.color, use_color,)
        # fmt: on

        action = self.colorize(config.action, level_style.color, use_color)

        return [
            f"{start}",
            f"{status} {level_style.icon}  {action} ── {config.target}",
            f"{end}",
        ]

    def format_details(
        self,
        details: Mapping[str, object],
        use_color: bool,
    ) -> list[str]:
        lines = []
        items = list(details.items())

        lines.append(f"{self.colorize('   ▼', self.style.purple, use_color)}")
        lines.append(
            f"{self.colorize('┌─-┴-──────-┐', self.style.success.color, use_color)}"
        )
        lines.append(
            f"{self.colorize('│ ✔ result ╭╯', self.style.success.color, use_color)}"
        )
        lines.append(
            f"{self.colorize('╰-─┬──────-╯', self.style.success.color, use_color)}"
        )

        for index, (key, value) in enumerate(items):
            connector = "└" if index == len(items) - 1 else "├"
            label = f"   {connector}-→ ◉ {key} :"

            lines.append(
                f"{self.colorize(label, self.style.purple, use_color)} {value}"
            )

        return lines

    def format_footer(self, use_color: bool) -> list[str]:
        line = f"◆←-{25 * '─'}-End process-{25 * '─'}-→◆"
        print(len(line))
        return [
            "",
            self.colorize(line, self.style.footer_color, use_color),
        ]

    def format_process(
        self,
        config: LogConfig,
        lines: list[str],
        use_color: bool,
    ) -> None:
        """À redéfinir dans chaque formatter."""

        raise NotImplementedError

    def format(
        self,
        level: str,
        config: LogConfig,
        use_color: bool,
    ) -> str:
        """Structure commune de tous les affichages."""

        lines = self.format_header(config, use_color)

        lines.extend(self.format_status(level, config, use_color))

        self.format_process(config, lines, use_color)

        # affiche le resultat
        if config.details:
            lines.extend(self.format_details(config.details, use_color))

        lines.extend(self.format_footer(use_color))

        return "\n".join(lines)

    def format_error(
        self,
        color: str,
        prefix: str,
        splitlines: list[str],
        use_color: bool,
        is_info: bool = False,
    ):
        lines: list[str] = []
        print(is_info)
        if not is_info:
            prefix_size = len(prefix)
            prefix = prefix_size * " "
        print(splitlines)
        lines.append(
            self.colorize(
                f"{prefix}│ ",
                color,
                use_color,
            )
        )

        for position, error_line in enumerate(splitlines):
            connector = "└" if position == len(splitlines) - 1 else "├"

            colorize = self.colorize(
                f"{prefix}{connector}→ ",
                color,
                use_color,
            )
            line = f"{colorize}{error_line}"
            lines.append(line)
        return lines
