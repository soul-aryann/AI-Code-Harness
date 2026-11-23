
from backend.contracts import ActionRequest, ActionResponse, JobStatus
from backend.interfaces import Harness, Repository


class Brain:
    def __init__(self, harness: Harness, repository: Repository):
        self.harness = harness
        self.repository = repository

    async def handle(self, request_id: str, request: ActionRequest) -> ActionResponse:
        await self.repository.create_job(request_id, request)
        await self.repository.update_job(request_id, JobStatus.RUNNING)
        try:
            result = await self.harness.run(request.action, request.input)
            response = ActionResponse(request_id, JobStatus.SUCCEEDED, result=result)
        except Exception as error:
            response = ActionResponse(request_id, JobStatus.FAILED, error=str(error))

        await self.repository.update_job(request_id, response.status, response)
        return response
    
