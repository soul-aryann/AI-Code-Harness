
class AgentLoop:
    async def run(self, action: str, prompt: str) -> str:
        return f"[{action}] {prompt}"
