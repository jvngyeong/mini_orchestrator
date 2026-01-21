from fastapi import FastAPI
from app.services.auth_service import login_user

routes = FastAPI() ### FastAPI 객체를 생성해줌.


# CORS 설정
from fastapi.middleware.cors import CORSMiddleware
routes.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # 모든 도메인 허용 (로컬 테스트용)
    allow_methods=["*"],
    allow_headers=["*"]
)

@routes.post("/login")
def login():
    data = await request.json()
    userID = data.get("userID")
    userPW = data.get("userPW")

    success, message = login_user(userID, userPW)
