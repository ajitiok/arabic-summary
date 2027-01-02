import re

from pydantic import BaseModel, ConfigDict, Field, field_validator

ARABIC = re.compile(r"[\u0600-\u06FF]")

class SummaryRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(min_length=20, max_length=8000)

    @field_validator("text")
    @classmethod
    def must_contain_arabic(cls, value:str) -> str:
        if re.search(ARABIC, value): 
            return value
        else:
            raise ValueError("Contain must be arabic")

class SummaryResult(BaseModel):
    title: str
    summary: str
    key_points: list[str]

 