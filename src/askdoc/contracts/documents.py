from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class IngestDocumentRequest(BaseModel):
    file_name: str = Field(min_length=1)
    content: str = Field(min_length=1)

    @field_validator("file_name")
    @classmethod
    def reject_blank_file_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("file_name must not be blank")
        return value


class IngestDocumentResponse(BaseModel):
    job_id: UUID
    status: str
