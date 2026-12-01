from enum import StrEnum


class TrackedFrameKey(StrEnum):
    NAME = "name"
    STEP_INDEX = "step_index"
    PARENT_ID = "parent_id"


class PipelineStepKey(StrEnum):
    NAME = "name"
    SUCCESS = "success"
    ERROR = "error"
    PARENT_ID = "parent_id"


class TraceEvent(StrEnum):
    CALL = "call"
    EXCEPTION = "exception"
    RETURN = "return"
