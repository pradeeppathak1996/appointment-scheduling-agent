from fastapi import FastAPI
from backend.api import chat, calendly_integration
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Appointment Scheduling Agent")

app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(calendly_integration.router, prefix="/api/calendly", tags=["calendly"])

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
