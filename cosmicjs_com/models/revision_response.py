from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .revision_revision_response import RevisionRevisionResponse, RevisionRevisionResponseDict


class RevisionResponse(SdkBaseModel):
    revision: RevisionRevisionResponse


class RevisionResponseDict(TypedDict):
    revision: RevisionRevisionResponseDict
