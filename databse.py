from decouple import config


# config database
POSTDB_NAME = config("POSTDB_NAME", cast=str, default="learn_fastapi_db")
POSTDB_USER = config("POSTDB_USER", cast=str, default="postgres")
POSTDB_PASSWORD = config("POSTDB_PASSWORD", cast=str, default="postgres")
POSTDB_HOST = config("POSTDB_HOST", cast=str, default="localhost")
POSTDB_PORT = config("POSTDB_PORT", cast=int, default=5434)

# option database
CONNECTION_POOL_MIN_SIZE = config("CONNECTION_POOL_MIN_SIZE", default=1, cast=int)
CONNECTION_POOL_MAX_SIZE = config("CONNECTION_POOL_MAX_SIZE", default=5, cast=int)
CONNECTION_MAX_QUERIES = config("CONNECTION_MAX_QUERIES", default=50000, cast=int)
MAX_INACTIVE_CONNECTION_LIFETIME = config("MAX_INACTIVE_CONNECTION_LIFETIME", cast=int, default=300)

TORTOISE_ORM_CONNECTION = {
    "connections": {
        # asyncpg://postgres:pass@db.host:5432/somedb
        "default": {
            "engine": "tortoise.backends.asyncpg",
            "credentials": {
                "host": "localhost",
                "port": 5434,
                "user": "postgres",
                "password": "postgres",
                "database": "learn_fastapi_db",
            },
            "minsize": CONNECTION_POOL_MIN_SIZE,
            "maxsize": CONNECTION_POOL_MAX_SIZE,
            "max_queries": CONNECTION_MAX_QUERIES,
            "max_inactive_connection_lifetime": MAX_INACTIVE_CONNECTION_LIFETIME,
        }
    },
    "apps": {
        "models": {
            "models": ["models_app"],
            "default_connection": "default",
        }
    }
}
