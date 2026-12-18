from fastapi import FastAPI

app = FastAPI(title="Bangtea")


@app.get("/")
def root():
    return {"message": "Bangtea API"}