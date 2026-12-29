# ilha_do_amor

Stardew Valley destrinchado em dados e código. Projeto de fã, não oficial.
Base: versão 1.6.15 (a 1.7 foi anunciada, ainda sem data).

## O que tem
| Arquivo em data/ | Conteúdo |
|---|---|
| culturas, arvores_frutiferas | plantio, preços e tempos |
| peixes | local, horário, estação, clima, dificuldade |
| moradores | aniversários, casamento, presentes amados |
| festivais, pacotes, minas | calendário e progressão |
| receitas_culinaria | os 81 pratos |
| receitas_fabricacao | principais itens (lista parcial) |
| artesanato, animais, coleta, minerais | produção e preços |
| construcoes, ferramentas, habilidades | custos e profissões |

Nomes de itens estão em inglês (como na wiki); culturas e festivais têm também
uma tradução livre em português.

## Como usar (Python 3.9+, sem dependências)
    python -m ilha culturas --estacao verao --dia 1
    python -m ilha presente Abigail
    python -m ilha aniversarios --estacao outono
    python -m ilha peixes --estacao primavera --clima chuva
    python -m ilha buscar "Iron Bar"
    python -m ilha exportar          # gera build/stardew.json e stardew.db
    python -m unittest

## Confiabilidade
Tempos de crescimento e rebrota das culturas foram comparados com a
[wiki oficial](https://stardewvalleywiki.com/crops). As outras tabelas foram
escritas de memória e não foram conferidas item a item: confira na wiki antes de
depender de um valor. Pacotes são os padrão (não os "remixados"). O lucro
calculado ignora fertilizante, profissões e colheitas extras.

## Aviso
Stardew Valley pertence à ConcernedApe. Este repositório não contém código,
imagens, músicas nem textos do jogo. A licença MIT cobre só o código daqui.
