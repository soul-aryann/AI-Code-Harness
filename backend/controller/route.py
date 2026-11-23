from uuid import uuid4

from backend.brain._main import Brain
from backend.contracts import ActionRequest, ActionResponse
from backend.interfaces import Authenticator


class Controller:
    def __init__(self, brain: Brain, authenticator: Authenticator):
        self.brain = brain
        self.authenticator = authenticator

    async def handle(self, request: ActionRequest, credential: str | None) -> ActionResponse:
        await self.authenticator.authenticate(credential)
        if not isinstance(request.action, str) or not request.action.strip():
            raise ValueError("action must be a non-empty string")
        if not isinstance(request.input, str) or not request.input.strip():
            raise ValueError("input must be a non-empty string")

        request_id = str(uuid4())
        return await self.brain.handle(request_id, request)
