import asyncio
from sync_version import sync_read_logs
from async_version import async_read_logs

if __name__ == "__main__":
    sync_read_logs("sample.log")
    asyncio.run(async_read_logs("sample.log"))
