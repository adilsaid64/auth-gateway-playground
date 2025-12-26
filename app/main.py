from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/")
def hello(request: Request) -> dict[str, str | None]:
    return {
        "message": "Hello from FastAPI 🚀",
        "user": request.headers.get("x-auth-request-user"),
        "email": request.headers.get("x-auth-request-email"),
    }
