"""PostgreSQL implementation of the job repository."""

from psycopg import AsyncConnection

from backend.contracts import ActionRequest, ActionResponse, JobStatus


class PostgresRepository:
    def __init__(self, connection: AsyncConnection):
        self._connection = connection

    @classmethod
    async def connect(cls, dsn: str) -> "PostgresRepository":
        connection = await AsyncConnection.connect(dsn)
        return cls(connection)

    async def initialize(self) -> None:
        await self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS jobs (
                request_id TEXT PRIMARY KEY,
                action TEXT NOT NULL,
                input_text TEXT NOT NULL,
                conversation_id TEXT,
                repository_id TEXT,
                status TEXT NOT NULL,
                result TEXT,
                error TEXT,
                created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            )
            """
        )
        await self._connection.commit()

    async def create_job(self, request_id: str, request: ActionRequest) -> None:
        await self._connection.execute(
            """
            INSERT INTO jobs
                (request_id, action, input_text, conversation_id, repository_id, status)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                request_id,
                request.action,
                request.input,
                request.conversation_id,
                request.repository_id,
                JobStatus.PENDING.value,
            ),
        )
        await self._connection.commit()

    async def update_job(
        self,
        request_id: str,
        status: JobStatus,
        response: ActionResponse | None = None,
    ) -> None:
        await self._connection.execute(
            """
            UPDATE jobs
            SET status = %s, result = %s, error = %s, updated_at = NOW()
            WHERE request_id = %s
            """,
            (
                status.value,
                response.result if response else None,
                response.error if response else None,
                request_id,
            ),
        )
        await self._connection.commit()

    async def close(self) -> None:
        await self._connection.close()
