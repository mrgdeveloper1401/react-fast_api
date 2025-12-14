from contextlib import asynccontextmanager
from decouple import config
from tortoise import Tortoise, connections
from fastapi import FastAPI
from databse import TORTOISE_ORM_CONNECTION


DEBUG = config("DEBUG", cast=bool, default=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await Tortoise.init(config=TORTOISE_ORM_CONNECTION)
    await Tortoise.generate_schemas(safe=True)
    yield
    # Shutdown
    await Tortoise.close_connections()


app = FastAPI(
    debug=DEBUG,
    lifespan=lifespan
)

# health db
@app.get("/health/db")
async def db_health():
    try:
        conn = connections.get("default")
        exec_query = await conn.execute_query("SELECT 1 + 1 as s;")
        return {
            "status": True,
            "message": "success",
            "result": exec_query
        }
    except Exception as e:
        return {
            "status": False,
            "message": "error",
            "result": str(e)
        }

