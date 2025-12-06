from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import cliente_routes, servico_routes, funcionario_routes, ordem_servico_routes, item_servico_routes

app = FastAPI(title="Sistema de OS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cliente_routes.router)
app.include_router(servico_routes.router)
app.include_router(funcionario_routes.router)
app.include_router(ordem_servico_routes.router)
app.include_router(item_servico_routes.router)

@app.get("/")
def home():
    return {"msg": "API Sistema de OS rodando!"}