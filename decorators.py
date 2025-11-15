import time
from functools import wraps
import asyncio


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[CALL] {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


def measure_time(func):
    """Декоратор для обычных (sync) функций."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[TIME] {func.__name__}: {end - start:.4f}s")
        return result
    return wrapper


def measure_time_async(func):
    """Декоратор для async-функций."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = await func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[TIME] {func.__name__}: {end - start:.4f}s")
        return result
    return wrapper
