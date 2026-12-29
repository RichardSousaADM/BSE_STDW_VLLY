"""Carrega as tabelas CSV de data/ e exporta para JSON e SQLite."""
import csv
import json
import sqlite3
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "data"


def tabelas():
    return sorted(p.stem for p in PASTA.glob("*.csv"))


def carregar(nome):
    with open(PASTA / f"{nome}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def buscar(termo):
    """Devolve (tabela, linha) para cada linha que contém o termo."""
    termo = termo.lower()
    return [(t, linha) for t in tabelas() for linha in carregar(t)
            if any(termo in (v or "").lower() for v in linha.values())]


def exportar(destino="build"):
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    tudo = {t: carregar(t) for t in tabelas()}
    (destino / "stardew.json").write_text(
        json.dumps(tudo, ensure_ascii=False, indent=2), encoding="utf-8")

    banco = destino / "stardew.db"
    banco.unlink(missing_ok=True)
    con = sqlite3.connect(banco)
    for tabela, linhas in tudo.items():
        colunas = list(linhas[0])
        nomes = ", ".join(f'"{c}"' for c in colunas)
        marcas = ", ".join("?" for _ in colunas)
        con.execute(f'CREATE TABLE "{tabela}" ({nomes})')
        con.executemany(f'INSERT INTO "{tabela}" VALUES ({marcas})',
                        [[linha[c] for c in colunas] for linha in linhas])
    con.commit()
    con.close()
    return destino
