from fastapi import FastAPI
import uvicorn
from fastapi import FastAPI
from mushrooms_app.predict import predict_router


avocado_app = FastAPI()
avocado_app.include_router(predict_router)


if __name__ == '__main__':
    uvicorn.run(avocado_app, host='127.0.0.1', port=8000)