from fastapi import FastAPI
import uvicorn
from routes import auth , user , admins , clients



app = FastAPI(title="Mon API avec FastAPI et PostgreSQL")

# Enregistrer les routes
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(admins.router)
app.include_router(clients.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
