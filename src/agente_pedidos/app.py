"""Ponto de entrada HTTP da aplicação.

`criar_app()` é uma fábrica: cada chamada monta uma aplicação nova. Os testes usam isso
para ter uma instância limpa, e nas próximas etapas a fábrica recebe as dependências
(banco, canal, modelo) por parâmetro, em vez de o código buscá-las em variáveis globais.
"""

from fastapi import FastAPI


def criar_app() -> FastAPI:
    app = FastAPI(title="Agente de pedidos")

    @app.get("/health")
    async def health() -> dict[str, str]:
        # async é seguro aqui porque nada bloqueia. Regra para as próximas rotas:
        # dentro de `async def` não pode haver I/O bloqueante (driver síncrono, requests,
        # time.sleep), senão o servidor inteiro trava esperando.
        return {"status": "ok"}

    return app


# Instância usada pelo servidor: `uvicorn agente_pedidos.app:app`.
app = criar_app()
