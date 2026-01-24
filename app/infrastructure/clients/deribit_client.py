import aiohttp

DERIBIT_BASE_URL = "https://www.deribit.com/api/v2"


class DeribitClient:
    def __init__(self):
        self.session: aiohttp.ClientSession | None = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def get_index_price(self, index_name: str) -> float:
        if not self.session:
            raise RuntimeError("Session not initialized")
        url = f"{DERIBIT_BASE_URL}/public/get_index_price?index_name={index_name}"
        async with self.session.get(url) as resp:
            data = await resp.json()
            if "result" not in data:
                raise ValueError(f"API error for {index_name}: {data}")
            return float(data["result"]["index_price"])
