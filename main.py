from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "My WhatsApp agent lives here. Nothing to see yet!"}