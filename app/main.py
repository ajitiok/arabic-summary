from fastapi import FastAPI

app = FastAPI(title="arabic-summary")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/about")
def about() ->dict[str, str]:
    return {"about": "arabic-summary : 0.1.0"}

@app.get("/hello/{name}")
def get_name(name: str) -> dict[str, str]:
    return {"message": f"Hello {name}"}