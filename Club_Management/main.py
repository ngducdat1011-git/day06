from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from db.database import Base, engine
from models.Club import Club
from models.ClubMember import ClubMember
from models.Activity import ClubActivity
from models.User import User
from routers import auth, users
from routers import club, activities

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(club.router)
app.include_router(activities.router)


@app.get("/")
def root():
    return {"message": "Chào mọi người nhé"}

@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }
    
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []

    for error in exc.errors():
        field = error["loc"][-1]
        error_type = error["type"]

        if error_type == "value_error":
            message = "Email không đúng định dạng"

        elif error_type == "string_too_short":
            message = f"{field} không được để trống"

        else:
            message = "Dữ liệu không hợp lệ."

        errors.append({
            "field": field,
            "message": message
        })

    return JSONResponse(
        status_code=422,
        content={
            "detail": errors
        }
    )