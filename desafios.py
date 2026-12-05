# -*- coding: utf-8 -*-
# desafios.py — soluções dos desafios das Fases 1 a 6.
# Rode com: python desafios.py
#
# Este arquivo é opcional: ele reúne as respostas dos desafios propostos
# ao fim de cada fase do roteiro.

from mapa import mapa_romenia, heuristica_bucareste


# ----- funções auxiliares (as mesmas da Fase 2) -----
def custo_da_estrada(origem, destino):
    """Devolve os km da estrada origem -> destino, ou None se ela não existe."""
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total


# ----- Desafio 1: consultas simples no mapa -----
def desafio1():
    print('=== Desafio 1 ===')

    print('Cidades com exatamente 1 estrada:')
    for cidade in mapa_romenia:
        if len(mapa_romenia[cidade]) == 1:
            print(' ', cidade)

    print('Cidades com h(n) menor que 200 km:')
    for cidade in heuristica_bucareste:
        if heuristica_bucareste[cidade] < 200:
            print(f'  {cidade:<15} h = {heuristica_bucareste[cidade]:>3} km')

    maior_custo = -1
    estrada_mais_longa = None
    for cidade in mapa_romenia:
        for vizinho, custo in mapa_romenia[cidade]:
            if custo > maior_custo:
                maior_custo = custo
                estrada_mais_longa = (cidade, vizinho)

    print('Estrada mais longa:', estrada_mais_longa[0], '-',
          estrada_mais_longa[1], f'= {maior_custo} km')


# ----- Desafio 2: custo e f(n) de um caminho mais longo -----
def desafio2():
    print()
    print('=== Desafio 2 ===')
    caminho = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta',
               'Craiova', 'Pitesti', 'Bucharest']
    print('Caminho:', ' -> '.join(caminho))
    print('Custo  :', custo_do_caminho(caminho), 'km')

    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        print(f'  {cidade:<15} {g:>5} {h:>5} {g + h:>5}')

    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        if g + heuristica_bucareste[cidade] > 418:
            print('Primeira cidade em que f passa de 418:', cidade)
            break


# ----- Desafio 3: expandir Sibiu à mão e ordenar por g -----
def desafio3():
    print()
    print('=== Desafio 3 ===')

    inicio = 'Arad'
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

    # expande Arad (igual à Fase 3)
    f, g, cidade, caminho = fronteira.pop(0)
    for vizinho, custo in mapa_romenia[cidade]:
        novo_g = g + custo
        novo_f = novo_g + heuristica_bucareste[vizinho]
        fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    fronteira.sort(key=lambda no: no[0])

    # expande Sibiu, ainda sem o conjunto explorados
    f, g, cidade, caminho = fronteira.pop(0)
    for vizinho, custo in mapa_romenia[cidade]:
        novo_g = g + custo
        novo_f = novo_g + heuristica_bucareste[vizinho]
        fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    fronteira.sort(key=lambda no: no[0])

    print('Fronteira depois de expandir Sibiu, ordenada por f:')
    for no in fronteira:
        print(f'  {no[2]}(f={no[0]}, g={no[1]})')
    print('Arad aparece porque a Fase 3 ainda não usa o conjunto explorados.')

    fronteira.sort(key=lambda no: no[1])
    print('A mesma fronteira ordenada por g (busca de custo uniforme):')
    for no in fronteira:
        print(f'  {no[2]}(g={no[1]}, f={no[0]})')
    print('Próximo nó pela ordem de g:', fronteira[0][2])


# ----- Desafio 4: range(1, 7) sem teste de objetivo -----
def desafio4():
    print()
    print('=== Desafio 4 ===')

    inicio = 'Arad'
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    for rodada in range(1, 7):
        fronteira.sort(key=lambda no: no[0])
        no = fronteira.pop(0)
        cidade = no[2]
        explorados.add(cidade)
        print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')

        for vizinho, custo in mapa_romenia[cidade]:
            if vizinho in explorados:
                continue
            novo_g = no[1] + custo
            novo_f = novo_g + heuristica_bucareste[vizinho]
            fronteira.append((novo_f, novo_g, vizinho, no[3] + [vizinho]))

    print('Na rodada 6 Bucharest saiu com f=418, mas o programa continuou')
    print('expandindo porque a Fase 4 ainda não tem o teste de objetivo.')


# ----- Desafio 5: busca gulosa e teste de objetivo ao gerar -----
def busca_gulosa(inicio, objetivo):
    """Busca gulosa: ordena somente por h(n)."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])
        f, g, cidade, caminho = fronteira.pop(0)

        if cidade == objetivo:
            return caminho, g
        if cidade in explorados:
            continue
        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:
            if vizinho not in explorados:
                novo_g = g + custo
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


def busca_objetivo_ao_gerar(inicio, objetivo):
    """A* com o teste de objetivo dentro do for, ao gerar o filho."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f, g, cidade, caminho = fronteira.pop(0)

        if cidade in explorados:
            continue
        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:
            if vizinho in explorados:
                continue
            novo_g = g + custo
            if vizinho == objetivo:
                return caminho + [vizinho], novo_g
            novo_f = novo_g + heuristica_bucareste[vizinho]
            fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


def desafio5():
    print()
    print('=== Desafio 5 ===')

    caminho, custo = busca_gulosa('Arad', 'Bucharest')
    print('Busca gulosa (só h):')
    print(' ', ' -> '.join(caminho), f'= {custo} km')

    caminho, custo = busca_objetivo_ao_gerar('Arad', 'Bucharest')
    print('Teste de objetivo ao gerar o filho:')
    print(' ', ' -> '.join(caminho), f'= {custo} km')
    print('Os dois param no caminho de 450 km: o teste cedo demais')
    print('aceita Bucharest antes de o nó de 418 km sair da fronteira.')


# ----- Desafio 6: heurística zero, outras origens e contagem -----
def busca_com_contagem(inicio, objetivo, grafo, heuristica):
    """A* que também devolve o número de iterações do while."""
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:
        iteracoes = iteracoes + 1
        fronteira.sort(key=lambda no: no[0])
        f, g, cidade, caminho = fronteira.pop(0)

        if cidade == objetivo:
            return caminho, g, iteracoes
        if cidade in explorados:
            continue
        explorados.add(cidade)

        for vizinho, custo in grafo[cidade]:
            if vizinho not in explorados:
                novo_g = g + custo
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf'), iteracoes


def desafio6():
    print()
    print('=== Desafio 6 ===')

    h_zero = {cidade: 0 for cidade in mapa_romenia}
    caminho, custo, iteracoes = busca_com_contagem(
        'Arad', 'Bucharest', mapa_romenia, h_zero)
    print('Com h(n) = 0 (busca de custo uniforme):')
    print(' Caminho  :', ' -> '.join(caminho))
    print(' Custo    :', custo, 'km')
    print(' Iterações:', iteracoes)

    print('Outras origens com a heurística real:')
    for origem in ['Lugoj', 'Mehadia', 'Eforie']:
        caminho, custo, iteracoes = busca_com_contagem(
            origem, 'Bucharest', mapa_romenia, heuristica_bucareste)
        print(f'  {origem:<10} {custo:>4} km em {iteracoes:>2} iterações: ',
              ' -> '.join(caminho))


def main():
    desafio1()
    desafio2()
    desafio3()
    desafio4()
    desafio5()
    desafio6()


if __name__ == '__main__':
    main()
