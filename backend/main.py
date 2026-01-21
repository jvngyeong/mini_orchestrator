from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse

app = FastAPI() ### FastAPI 객체를 생성해줌.

# CORS 설정
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 모든 도메인 허용 (로컬 테스트용)
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def index():
    return {"message" : "Hello Python Server!!"}