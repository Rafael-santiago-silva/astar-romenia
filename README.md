# astar-romenia

Busca **A\*** de Arad a Bucareste no mapa rodoviário da Romênia (Russell & Norvig, capítulo 3), feita em Python como trabalho da disciplina de Engenharia de Software.

O programa encontra o caminho de menor custo entre Arad e Bucharest usando a fórmula:

```text
f(n) = g(n) + h(n)
```

- `g(n)`: quilômetros já percorridos desde Arad até a cidade `n`;
- `h(n)`: distância em linha reta de `n` até Bucharest (heurística admissível);
- `f(n)`: estimativa do custo total da viagem passando por `n`.

O resultado é o caminho de **418 km em 4 passos**, igual à Figura 3.24 do livro:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

## Como rodar

Requisito: Python 3.10 ou superior.

```bash
python a_estrela.py
```

Se o comando `python` não estiver disponível no Windows, use `py`:

```bash
py a_estrela.py
```

Também é possível rodar com o [uv](https://docs.astral.sh/uv/), sem instalar nada globalmente:

```bash
uv run --no-project python a_estrela.py
```

## Saída esperada

```text
--- Busca A* de Arad para Bucharest ---
1. Expandindo: Arad | g(n)=0, h(n)=366 -> f(n)=366
   fronteira: Sibiu(393), Timisoara(447), Zerind(449)
...
6. Expandindo: Bucharest | g(n)=418, h(n)=0 -> f(n)=418

--- Resultado ---
Caminho encontrado: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Custo real total: 418 km em 4 passos
Conferido: igual ao livro (418 km, 4 passos).
```

O programa também roda a busca a partir de outras cidades e imprime o custo de cada uma.

## Estrutura do projeto

| Arquivo | Fase | Conteúdo |
|---|---|---|
| `mapa.py` | 1 | Dados do mapa da Romênia e da heurística `h(n)` até Bucharest. |
| `fase1_explorar.py` | 1 | Navegação nos dados: `dict`, `list`, `tuple`, `for` e f-strings. |
| `fase2_caminhos.py` | 2 | Funções `custo_da_estrada`, `custo_do_caminho` e `mostrar_g_h_f`. |
| `fase3_fronteira.py` | 3 | O nó `(f, g, cidade, caminho)`, a fronteira e a primeira expansão à mão. |
| `fase4_expandir.py` | 4 | Função `expandir(no, explorados)` e o conjunto `explorados`. |
| `fase5_busca.py` | 5 | O laço `while` completo da busca A*. |
| `a_estrela.py` | 6 | Programa final, com rastro das iterações e teste de regressão. |
| `desafios.py` | — | Respostas dos desafios propostos ao fim das fases. |

Cada fase é um arquivo separado que importa os dados de `mapa.py`:

```python
from mapa import mapa_romenia, heuristica_bucareste
```

Assim, se uma fase nova não funcionar, as anteriores continuam disponíveis para comparação.

## Como o A* funciona

1. A fronteira começa com o nó de Arad: `(f=366, g=0, 'Arad', ['Arad'])`.
2. Enquanto houver nós na fronteira:
   - ordena a fronteira por `f` e retira o nó de menor `f`;
   - se a cidade retirada for o objetivo, devolve o caminho e o custo `g`;
   - se a cidade já foi explorada, descarta o nó;
   - marca a cidade como explorada e gera os filhos ainda não explorados.
3. Se a fronteira esvaziar, não existe caminho.

O teste de objetivo é feito **ao retirar** o nó da fronteira, não ao gerá-lo. É isso que garante o caminho ótimo: Bucharest chega a entrar na fronteira com 450 km (via Fagaras), mas o nó de 418 km (via Pitesti) sai antes.

## Fases e commits

O histórico foi organizado com um commit por fase:

| Commit | Conteúdo |
|---|---|
| `Fase 1: dados do mapa e exploração` | `fase1_explorar.py` |
| `Fase 2: custo de caminho e valores g, h, f` | `fase2_caminhos.py` |
| `Fase 3: nó de busca e fronteira` | `fase3_fronteira.py` |
| `Fase 4: função expandir e conjunto de explorados` | `fase4_expandir.py` |
| `Fase 5: busca A* com laço while` | `fase5_busca.py` |
| `Fase 6: programa A* completo` | `a_estrela.py` |
| `Desafios das fases 1 a 6` | `desafios.py` |
| `README com instruções e resultado` | `README.md` |

A versão entregue está marcada com a tag **`v1.0`**.

## Desafios

O arquivo `desafios.py` responde aos desafios de todas as fases:

- cidades com exatamente 1 estrada;
- cidades com `h(n) < 200 km`;
- estrada mais longa do mapa;
- custo e valores `g`, `h` e `f` de um caminho alternativo;
- expansão manual de Sibiu e ordenação por `g`;
- comportamento do laço sem teste de objetivo;
- busca gulosa e teste de objetivo ao gerar o filho;
- busca com `h(n) = 0` (custo uniforme) e contagem de iterações.

Para rodar:

```bash
python desafios.py
```

## Referência

RUSSELL, S.; NORVIG, P. **Inteligência Artificial**. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3: Resolução de problemas por meio de busca (seções 3.1, 3.3 e 3.5.2; Figuras 3.2, 3.22 e 3.24).

## Autor

Rafael Santiago Silva
