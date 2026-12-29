"""Mecânicas do jogo reimplementadas do zero a partir das regras conhecidas."""
from math import ceil, floor

QUALIDADE = {"normal": 1.0, "prata": 1.25, "ouro": 1.5, "iridio": 2.0}
XP_POR_NIVEL = [100, 380, 770, 1300, 2150, 3300, 4800, 6900, 10000, 15000]
PONTOS_POR_CORACAO = 250
PRESENTE = {"amado": 80, "gostado": 45, "neutro": 20,
            "desgostado": -20, "odiado": -40}
QUALIDADE_PRESENTE = {"normal": 1.0, "prata": 1.1, "ouro": 1.25, "iridio": 1.5}


def preco(base, qualidade="normal", bonus=0.0):
    """Preço de venda. bonus: 0.1 (Tiller), 0.4 (Artisan) etc."""
    return floor(floor(base * QUALIDADE[qualidade]) * (1 + bonus))


def nivel(xp):
    return sum(xp >= limite for limite in XP_POR_NIVEL)


def pontos_presente(gosto, qualidade="normal", aniversario=False,
                    estrela_do_inverno=False):
    pontos = PRESENTE[gosto]
    if pontos > 20:  # qualidade só aumenta presentes amados ou gostados
        pontos *= QUALIDADE_PRESENTE[qualidade]
    multiplicador = 8 if aniversario else 5 if estrela_do_inverno else 1
    return int(pontos * multiplicador)


def dias_de_crescimento(dias, aceleracao=0.0):
    """Aproximação. aceleracao: 0.10 Agriculturist/Speed-Gro, 0.25 Deluxe."""
    return dias - ceil(dias * aceleracao - 1e-9)


def datas_de_colheita(dias, rebrota=0, dia_plantio=1, ultimo_dia=28):
    """Dias (contados desde o dia 1 da estação) em que há colheita."""
    dia = dia_plantio + dias
    datas = []
    while dia <= ultimo_dia:
        datas.append(dia)
        if not rebrota:
            break
        dia += rebrota
    return datas


def lucro_cultura(cultura, dia_plantio=1, aceleracao=0.0):
    """Lucro de UMA semente, qualidade normal, sem replantio."""
    estacoes = len(cultura["estacoes"].split("|"))
    colheitas = datas_de_colheita(
        dias_de_crescimento(int(cultura["dias"]), aceleracao),
        int(cultura["rebrota"]), dia_plantio, 28 * estacoes)
    if not colheitas:
        return None
    receita = len(colheitas) * int(cultura["preco_venda"]) * int(cultura["por_colheita"])
    lucro = receita - int(cultura["preco_semente"] or 0)
    return {"colheitas": len(colheitas), "lucro": lucro,
            "ouro_por_dia": round(lucro / (colheitas[-1] - dia_plantio), 2)}
