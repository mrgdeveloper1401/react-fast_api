from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "post" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "title" VARCHAR(255) NOT NULL,
    "content" TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlm9v2jAQxr8KyqtOYlPL6FrtHUX7qw6mjlWVqioyyREsHDu1Lxuo4rvP5yQ4QIlAmr"
    "Yh7R0899i+++l8zlOQqhiEefVVGQzetp4CyVKwP9b0ditgWeZVEpCNhTNmlWNsULOIdpkw"
    "YcBKMZhI8wy5klaVuRAkqsgauUy8lEv+mEOIKgGcgraB+wcrcxnDHEz1N5uFEw4iXkuTx3"
    "S200NcZE77JPG9M9Jp4zBSIk+lN2cLnCq5cnPp0k9AgmYItD3qnNKn7Moqq4qKTL2lSLG2"
    "JoYJywXWyt2TQaQk8bPZGFdgQqe87Jx1L7qXr990L63FZbJSLpZFeb72YqEjMBgFSxdnyA"
    "qHw+i5IUe73Ra6/pTp59mtFmzgs0lv4qtgNfGrBA/QN81vIpiyeShAJjglbOfnDbxuezf9"
    "j72bE+t6QdUo28hFdw/KUKeIEVQP0Z6IULTPOsYRzHe0YG3JsYBs4DZ6dzeipFNjHkUd18"
    "mX3p0jmS7KyPVw8KGy1/D2r4dXlird78ms1qkkjFk0+8l0HG5FVEft8m6H0k66qTDJEseK"
    "Kqb6ymnXA82j6XNzsIw0TkLmPf9n4RHNwh+gDaV0wDSsLTmWa/wH5iFdjQMglvbjBHh2er"
    "oHQOvaCdDF9nxQPn8bDg59UL5LW+B9zCNstwQ3+PBvYm2gSFU3Py+bL0m7+B5NtNvFbfDX"
    "n5flL5Vfn8c="
)
