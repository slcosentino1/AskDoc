import pytest
from pydantic import ValidationError

from askdoc.contracts.documents import IngestDocumentRequest


def test_ingest_request_rejects_whitespace_only_file_name() -> None:
    with pytest.raises(ValidationError, match="file_name must not be blank"):
        IngestDocumentRequest(file_name=" \t\n ", content="text")
