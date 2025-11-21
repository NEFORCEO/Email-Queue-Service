
from fastapi import FastAPI
from client.lifespan import lifespan
from api.router.router import router


app = FastAPI(lifespan=lifespan)
app.include_router(router)
    

#uvicorn main:app --reload 




