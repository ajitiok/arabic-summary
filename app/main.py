from fastapi import FastAPI, Depends
from typing import Annotated

from app.summarizer import FakeSummarizer, Summarizer
from app.schemas import SummaryRequest, SummaryResult


app = FastAPI(title="arabic-summary")


def get_summarizer():
    return FakeSummarizer()

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/about")
def about() ->dict[str, str]:
    return {"about": "arabic-summary : 0.1.0"}

@app.get("/hello/{name}")
def get_name(name: str) -> dict[str, str]:
    return {"message": f"Hello {name}"}

@app.post("/summaries")
def read_summarizer(body: SummaryRequest, summarizer: Annotated[Summarizer, Depends(get_summarizer)]) -> SummaryResult:
    return summarizer.summarize(body.text)