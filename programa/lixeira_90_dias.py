"""Lixeira de 90 dias (decisao 59 de Paulo, 2026-12-27).

Regra: item apagado fica recuperavel por 90 dias. Depois de 90 dias esta
expirado e pode ser excluido em definitivo, em lote, com autorizacao.
Este programa so classifica e simula. Ele nao apaga nada: nao existe caminho
de exclusao aqui. Apagar de verdade e outro passo, com ordem e lote.
"""
from datetime import date

PRAZO_DIAS = 90


def idade_dias(apagado_em: date, hoje: date) -> int:
    return (hoje - apagado_em).days


def estado(apagado_em: date, hoje: date) -> str:
    idade = idade_dias(apagado_em, hoje)
    if idade < 0:
        return "erro-data-futura"
    if idade <= PRAZO_DIAS:
        return "recuperavel"
    return "expirado"


def simular(itens, hoje: date):
    """itens: lista de (nome, data_apagado). Retorna lista de dicts, sem apagar."""
    return [
        {"nome": nome, "idade_dias": idade_dias(data, hoje), "estado": estado(data, hoje)}
        for nome, data in itens
    ]


if __name__ == "__main__":
    hoje = date.today()
    from datetime import timedelta

    exemplo = [
        ("apagado-hoje", hoje),
        ("apagado-90-dias", hoje - timedelta(days=90)),
        ("apagado-91-dias", hoje - timedelta(days=91)),
    ]
    for linha in simular(exemplo, hoje):
        print(linha)
    print("simulacao, nada apagado")
