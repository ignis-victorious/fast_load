#
#  Import LIBRARIES
import time
from fastapi import FastAPI
# from fastapi import FastAPI, File, UploadFile
#  Import FILES
#


timestr: str = time.strftime("%Y%m%d-%H%M%S")


app: FastAPI = FastAPI()

@app.get(path="/")
def read_root() -> dict[str, str]:
    return {"Hello": "FastAPI"}

# if __name__ == '__main__':
#     uvicorn.run(app=app, host="127.0.0.1", port=8000)