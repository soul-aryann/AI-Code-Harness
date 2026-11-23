import asyncio
import os

from backend.brain._main import Brain
from backend.auth import StaticTokenAuthenticator
from backend.contracts import ActionRequest
from backend.controller.route import Controller
from backend.db import PostgresRepository
from backend.harness.agent_loop import AgentLoop


async def main() -> None:
    database_url = os.environ["DATABASE_URL"]
    repository = await PostgresRepository.connect(database_url)
    try:
        await repository.initialize()
        brain = Brain(AgentLoop(), repository)
        controller = Controller(brain, StaticTokenAuthenticator("dev-token"))
        request = ActionRequest(action="echo", input="hello")
        response = await controller.handle(request, credential="dev-token")
        print(response)

        invalid_request = ActionRequest(action="echo", input="")
        try:
            await controller.handle(invalid_request, credential="dev-token")
        except ValueError as error:
            print(f"Rejected: {error}")
    finally:
        await repository.close()


if __name__ == "__main__":
    asyncio.run(main())
