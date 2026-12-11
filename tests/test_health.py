"""Testes da rota de saúde (/health).

A rota existe para o CI, o deploy e o monitoramento saberem se o processo está vivo.
Ela não toca banco nem LLM: se dependesse deles, uma falha externa derrubaria o check
e o orquestrador reiniciaria um processo que está saudável.
"""

from fastapi.testclient import TestClient

from agente_pedidos.app import criar_app


def cliente() -> TestClient:
    # Cada teste cria a própria aplicação: nenhum estado vaza de um teste para outro.
    return TestClient(criar_app())


def test_health_responde_ok() -> None:
    resposta = cliente().get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}


def test_health_recusa_metodo_de_escrita() -> None:
    # Caso negativo: /health é só leitura; POST deve ser recusado com 405.
    resposta = cliente().post("/health")

    assert resposta.status_code == 405


def test_rota_inexistente_devolve_404() -> None:
    # Caso negativo: rota desconhecida não pode cair em nenhum handler por engano.
    resposta = cliente().get("/nao-existe")

    assert resposta.status_code == 404
