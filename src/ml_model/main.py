from fastapi import FastAPI
from starlette.responses import JSONResponse
from starlette.status import HTTP_200_OK

app = FastAPI()


# TODO: lifespan com asynccontextmanager


@app.get('/hello')
async def hello() -> JSONResponse:
    return JSONResponse(content={'hello': 'world'}, status_code=HTTP_200_OK)
