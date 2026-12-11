import uvicorn

from task_manager.config import APP_PORT


if __name__ == "__main__":

    uvicorn.run(
        "api:app", 
        host="127.0.0.1", 
        port=APP_PORT, 
        reload=True
    )
