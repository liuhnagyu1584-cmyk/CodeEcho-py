from pydantic import BaseModel, Field
from typing import Literal


class CommentRequest(BaseModel):
    code: str = Field(..., min_length=1, description="用户输入的代码")
    code_type: Literal["typescript", "javascript", "react", "vue", "html", "css"] = Field(
        ..., description="代码语言类型"
    )


class CommentResponse(BaseModel):
    code: int
    message: str
    data: str | None = None
