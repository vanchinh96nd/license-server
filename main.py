from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Server is running fine!"}

@app.get("/verify")
def verify_key(key: str):
    if key == "my_secret_key":
        return {"valid": True, "message": "Key accepted"}
    return {"valid": False, "message": "Invalid key"}
