import os

# 기본 폴더 구조 정의
folders = [
    "app",
    "app/routers",
    "app/services",
    "app/models",
    "app/schemas",
    "app/config",
]

# 기본 파일 템플릿
files = {
    "app/main.py": """from fastapi import FastAPI
from app.routers import user_router

app = FastAPI()

# 라우터 등록
app.include_router(user_router.router)

@app.get("/")
async def root():
    return {"message": "FastAPI 프로젝트 생성 완료!"}
""",

    "app/routers/user_router.py": """from fastapi import APIRouter
from app.schemas.user_schema import UserCreate
from app.services.user_service import create_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/")
async def create_user_api(user: UserCreate):
    return create_user(user)
""",

    "app/services/user_service.py": """def create_user(user):
    return {"result": f"User {user.name} 생성됨"}
""",

    "app/schemas/user_schema.py": """from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
""",

    "app/config/db.py": """# MySQL 연결은 추후 추가 예정
# 필요 시 SQLAlchemy 또는 aiomysql 사용 가능

def get_db():
    pass
""",

    "requirements.txt": """fastapi
uvicorn[standard]
pydantic
"""
}

def create_project():
    print("📁 FastAPI 프로젝트 자동 생성 시작...\n")

    # 폴더 생성
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"폴더 생성: {folder}")

    # 파일 생성
    for file_path, content in files.items():
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"파일 생성: {file_path}")

    print("\n🎉 FastAPI 프로젝트 생성 완료!")
    print("👉 서버 실행:   uvicorn app.main:app --reload")

if __name__ == "__main__":
    create_project()