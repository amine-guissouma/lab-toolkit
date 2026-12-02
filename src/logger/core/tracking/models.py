from enum import StrEnum
from typing import TypedDict


class StepStatus(StrEnum):
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    INFO = "INFO"


class PipelineStepDict(TypedDict):
    name: str
    status: StepStatus | None
    error: str | None
    parent_id: int | None
    is_origin: bool


class TrackedFrameDict(TypedDict):
    name: str
    step_index: int
    parent_id: int | None


DEFAULT_EXCLUDED_FUNCTIONS: set[str] = {
    "__init__",
    "__new__",
    "__repr__",
    "__str__",
    "<genexpr>",
    "<listcomp>",
    "<dictcomp>",
    "<setcomp>",
    "<lambda>",
}
