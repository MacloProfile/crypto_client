import aiohttp

DERIBIT_BASE_URL = "https://www.deribit.com/api/v2"


class DeribitClient:
    def __init__(self):
        self.session: aiohttp.ClientSession | None = None

    async def _get_session(self) -> aiohttp.ClientSession:
        if not self.session:
            self.session = aiohttp.ClientSession()
        return self.session

    async def get_index_price(self, index_name: str) -> float:
        session = await self._get_session()
        url = f"{DERIBIT_BASE_URL}/public/get_index_price?index_name={index_name}"
        async with session.get(url) as resp:
            data = await resp.json()
            if "result" not in data:
                raise ValueError(f"API error for {index_name}: {data}")
            return float(data["result"]["index_price"])

    async def close(self):
        if self.session:
            await self.session.close()
