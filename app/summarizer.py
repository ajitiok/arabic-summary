from typing import Protocol

from app.schemas import SummaryResult

class Summarizer(Protocol):
    def summarize(self, text: str) -> SummaryResult:
        ...


class FakeSummarizer: 
    def summarize(self, text: str) -> SummaryResult:
        return SummaryResult(title="This is Title", summary="This is summary", key_points=["summary"])