import uvicorn

if __name__ == "__main__":
    uvicorn.run("config.asgi:application", host="0.0.0.0", port=3000, reload=True)
