from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from database import Base, engine
from routers.menu_router import router
from response import api_response

app = FastAPI(
    title="Catering Menu Management API"
)

# Tạo bảng
Base.metadata.create_all(bind=engine)

# Đăng ký router
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Catering Menu Management API"
    }


# Custom HTTP Exception
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    error = None

    if exc.status_code == 404:
        error = "Not Found"
    elif exc.status_code == 400:
        error = "Bad Request"
    elif exc.status_code == 500:
        error = "Internal Server Error"
    else:
        error = "Error"

    return JSONResponse(
        status_code=exc.status_code,
        content=api_response(
            status_code=exc.status_code,
            message=str(exc.detail),
            error=error,
            data=None,
            path=request.url.path
        )
    )


# Exception ngoài dự kiến
@app.exception_handler(Exception)
async def exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=api_response(
            status_code=500,
            message="Internal Server Error",
            error="Internal Server Error",
            data=None,
            path=request.url.path
        )
    )