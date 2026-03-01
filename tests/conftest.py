import asyncio
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.db import Base, get_db

# -----------------------------
# TEST DATABASE (SQLite memory)
# -----------------------------
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine_test = create_async_engine(
    TEST_DATABASE_URL, echo=False, future=True
)

async_session_maker = sessionmaker(
    engine_test, expire_on_commit=False, class_=AsyncSession
)


# -----------------------------
# Override dependency
# -----------------------------
async def override_get_db():
    async with async_session_maker() as session:
        yield session


app.dependency_overrides[get_db] = override_get_db


# -----------------------------
# Database setup and teardown
# -----------------------------
@pytest.fixture(scope="session")
def event_loop():
    """Force a single event loop for entire test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session", autouse=True)
async def prepare_database():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


# -----------------------------
# HTTPX test client (correct)
# -----------------------------
@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as ac:
        yield ac