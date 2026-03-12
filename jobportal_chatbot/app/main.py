from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse
from app.session import get_or_create_session
from app.state_machine import handle_message
from app.config import APP_NAME , VERSION
from pydantic_settings import BaseSettings

from fastapi.middleware.cors import CORSMiddleware

from mangum import Mangum




app = FastAPI(
    app_name = APP_NAME,
    version= VERSION
)

handler = Mangum(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*",
    ],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def index():
    return {"message": "Welcome into The Dashboard "}


@app.get("\health")
def health():
    return {"health" : "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id, session = get_or_create_session(request.session_id)

    response = handle_message(
        session=session,
        message=request.message,
        action_id=request.action_id,
    )

    return ChatResponse(
        session_id=session_id,
        reply=response["reply"],
        buttons=response["buttons"],
        input_enabled=response["input_enabled"],
    )