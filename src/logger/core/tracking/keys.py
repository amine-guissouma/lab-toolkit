from enum import StrEnum


class TrackedFrameKey(StrEnum):
    NAME = "name"
    STEP_INDEX = "step_index"
    PARENT_ID = "parent_id"


class PipelineStepKey(StrEnum):
    NAME = "name"
    STATUS = "status"
    ERROR = "error"
    PARENT_ID = "parent_id"


class TraceEvent(StrEnum):
    CALL = "call"
    LINE = "line"
    EXCEPTION = "exception"
    RETURN = "return"
