from typing import Protocol

from backend.contracts import ActionRequest, ActionResponse, JobStatus

class Harness(Protocol):
    async def run(self, action: str, prompt: str) -> str: ...


class Authenticator(Protocol):
    async def authenticate(self, credential: str | None) -> None: ...


class Repository(Protocol):
    async def create_job(self, request_id: str, request: ActionRequest) -> None: ...
    async def update_job(self, request_id: str, status: JobStatus, response: ActionResponse | None = None) -> None: ...
