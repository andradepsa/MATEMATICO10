from datetime import date, timedelta

from lixeira_90_dias import estado, simular

HOJE = date(2026, 12, 27)


def test_recuperavel_dentro_da_graca():
    assert estado(HOJE, HOJE) == "recuperavel"
    assert estado(HOJE - timedelta(days=89), HOJE) == "recuperavel"
    assert estado(HOJE - timedelta(days=90), HOJE) == "recuperavel"


def test_expirado_depois_da_graca():
    assert estado(HOJE - timedelta(days=91), HOJE) == "expirado"
    assert estado(HOJE - timedelta(days=365), HOJE) == "expirado"


def test_data_futura_e_erro():
    assert estado(HOJE + timedelta(days=1), HOJE) == "erro-data-futura"


def test_simulacao_nao_apaga():
    itens = [("a", HOJE), ("b", HOJE - timedelta(days=91))]
    resultado = simular(itens, HOJE)
    assert [r["estado"] for r in resultado] == ["recuperavel", "expirado"]
    assert len(itens) == 2
