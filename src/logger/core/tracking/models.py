from typing import TypedDict


class PipelineStepDict(TypedDict):
    name: str
    success: bool | None
    error: str | None
    parent_id: int | None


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
