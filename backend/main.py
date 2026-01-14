from fastapi import FastAPI

app = FastAPI(title="Personal Knowledge Base API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Personal Knowledge Base API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
