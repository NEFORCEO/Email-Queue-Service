from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from api.broker.broker import broker


@asynccontextmanager
async def lifespan(app: FastAPI):
    await broker.start() 
    logging.info("Start app")
    yield
    await broker.stop()
    logging.info("Close app")