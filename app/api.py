from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
import math
import asyncio
from app.database import log_request
from app.cache import get_from_cache, save_to_cache

router = APIRouter()


class PowRequest(BaseModel):
    x: int = Field(..., description="Baza numerica")
    y: int = Field(..., description="Exponentul")


class FibonacciRequest(BaseModel):
    n: int = Field(..., description="Indice in sirul Fibonacci")


class FactorialRequest(BaseModel):
    n: int = Field(..., description="Numar pentru factorial")


@router.post("/pow", response_model=int)
async def pow_endpoint(request: PowRequest):
    cached = get_from_cache("pow", {"x": request.x, "y": request.y})
    if cached is not None:
        return cached
    await asyncio.sleep(0)
    result = request.x ** request.y
    save_to_cache("pow", {"x": request.x, "y": request.y}, result)
    log_request("pow", {"x": request.x, "y": request.y}, result)
    return result


@router.post("/fibonacci", response_model=int)
async def fibonacci_endpoint(request: FibonacciRequest):
    cached = get_from_cache("fibonacci", {"n": request.n})
    if cached is not None:
        return cached
    result = await async_fibonacci(request.n)
    save_to_cache("fibonacci", {"n": request.n}, result)
    log_request("fibonacci", {"n": request.n}, result)
    return result


@router.post("/factorial", response_model=int)
async def factorial_endpoint(request: FactorialRequest):
    cached = get_from_cache("factorial", {"n": request.n})
    if cached is not None:
        return cached
    result = await asyncio.to_thread(math.factorial, request.n)
    save_to_cache("factorial", {"n": request.n}, result)
    log_request("factorial", {"n": request.n}, result)
    return result
    
@router.get("/health", response_model=dict)
async def health_check():
    """Health check endpoint for monitoring."""
    return {"status": "ok"}


# Funcție asincronă pentru fibonacci (evită blocarea)
async def async_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(n - 1):
        await asyncio.sleep(0)  # cedare controlului (opțional)
        a, b = b, a + b
    return b