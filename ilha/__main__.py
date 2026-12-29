"""Uso: python -m ilha --help"""
import argparse

from . import dados, formulas

ESTACOES = ["primavera", "verao", "outono", "inverno"]


def culturas(args):
    resultado = []
    for c in dados.carregar("culturas"):
        if args.estacao not in c["estacoes"].split("|"):
            continue
        r = formulas.lucro_cultura(c, args.dia)
        if r:
            resultado.append((r["ouro_por_dia"], c, r))
    print(f"{'cultura':<20}{'colheitas':>10}{'lucro':>8}{'ouro/dia':>10}")
    for opd, c, r in sorted(resultado, key=lambda x: -x[0]):
        aviso = "" if c["preco_semente"] else "  (semente não vendida: custo 0)"
        print(f"{c['nome']:<20}{r['colheitas']:>10}{r['lucro']:>8}{opd:>10}{aviso}")


def presente(args):
    for m in dados.carregar("moradores"):
        if m["nome"].lower() == args.morador.lower():
            print(f"{m['nome']} | aniversário: {m['estacao']} {m['dia']}")
            for item in m["presentes_amados"].split("|"):
                print(" -", item)
            return
    print("Morador não encontrado.")


def aniversarios(args):
    lista = [m for m in dados.carregar("moradores") if m["estacao"] == args.estacao]
    for m in sorted(lista, key=lambda m: int(m["dia"])):
        print(f"{m['dia']:>2}  {m['nome']}")


def peixes(args):
    for p in dados.carregar("peixes"):
        estacoes = p["estacoes"].split("|")
        if args.estacao not in estacoes and "todas" not in estacoes:
            continue
        if args.clima and p["clima"] not in (args.clima, "qualquer"):
            continue
        print(f"{p['nome']:<18}{p['preco']:>6}g  {p['horario']:<10} {p['local']}")


def buscar(args):
    for tabela, linha in dados.buscar(args.termo):
        print(f"[{tabela}]", " | ".join(v for v in linha.values() if v))


def exportar(args):
    print("Gerado em", dados.exportar(args.destino))


def main():
    ap = argparse.ArgumentParser(prog="ilha", description="Ilha do Amor")
    sub = ap.add_subparsers(required=True)

    p = sub.add_parser("culturas", help="ranking de lucro por semente")
    p.add_argument("--estacao", choices=ESTACOES, required=True)
    p.add_argument("--dia", type=int, default=1, help="dia do plantio")
    p.set_defaults(func=culturas)

    p = sub.add_parser("presente", help="presentes amados de um morador")
    p.add_argument("morador")
    p.set_defaults(func=presente)

    p = sub.add_parser("aniversarios")
    p.add_argument("--estacao", choices=ESTACOES, required=True)
    p.set_defaults(func=aniversarios)

    p = sub.add_parser("peixes")
    p.add_argument("--estacao", choices=ESTACOES, required=True)
    p.add_argument("--clima", choices=["sol", "chuva"])
    p.set_defaults(func=peixes)

    p = sub.add_parser("buscar", help="procura um termo em todas as tabelas")
    p.add_argument("termo")
    p.set_defaults(func=buscar)

    p = sub.add_parser("exportar", help="gera JSON e SQLite")
    p.add_argument("--destino", default="build")
    p.set_defaults(func=exportar)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
