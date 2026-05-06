from fastapi import APIRouter
from app.models.schemas import CommentRequest, CommentResponse
from app.services.llm_service import call_llm_api

router = APIRouter()


@router.post("/api/generate-comment", response_model=CommentResponse)
async def generate_comment(request: CommentRequest):
    try:
        result_code = await call_llm_api(request.code, request.code_type)
        return CommentResponse(code=200, message="生成成功", data=result_code)
    except Exception as e:
        return CommentResponse(code=500, message=f"服务内部错误: {str(e)}", data="")
