import json
from collections import defaultdict, deque

class Grafo:
    def __init__(self):
       self.adj = defaultdict(set)

    def adicionar_aresta(self, a, b):
        # conecta dois nós nos dois lados 
        self.adj[a].add(b)
        self.adj[b].add(a)

    def adicionar_no(self, v):
         _ = self.adj[v]

def carregar_grafo(caminho_json):
    grafo = Grafo()

    with open(caminho_json, "r", encoding="utf-8") as f:
        filmes = json.load(f)
    for filme in filmes:

        id_filme = filme.get("id")

        titulo = filme.get("title", "").strip()

        no_filme = f"MOVIE:{id_filme}:{titulo}"
        
        grafo.adicionar_no(no_filme)

        for ator in filme.get("cast", []):
            nome_ator = ator.strip()
            grafo.adicionar_no(nome_ator)
            grafo.adicionar_aresta(no_filme, nome_ator)

    return grafo
    # grafo pronto


# BFS — busca em largura pra encontrar o menor caminho
def bfs_caminhos_minimos(grafo, origem, destino):
    if origem not in grafo.adj or destino not in grafo.adj:
        return []
    # retorna lista vazia.

    pais = defaultdict(list) 
    nivel = {origem: 0} #distancia do nó á origem
    fila = deque([origem])
    nivel_encontrado = None

    while fila:
        no = fila.popleft()
        nivel_atual = nivel[no]
        if nivel_encontrado is not None and nivel_atual > nivel_encontrado:
            continue
        for vizinho in grafo.adj[no]:
            if vizinho not in nivel:
                nivel[vizinho] = nivel_atual + 1
                pais[vizinho].append(no)
                fila.append(vizinho)
                if vizinho == destino:
                    nivel_encontrado = nivel[vizinho]

            elif nivel[vizinho] == nivel_atual + 1:
                pais[vizinho].append(no)
                
    if destino not in pais and destino != origem:
        return []

    if origem == destino:
        return [[origem]]
    #se origem e destino são o mesmo ator, o caminho é ele mesmo

    resultados = []
    # Lista q guarda todos os caminhos encontrados

    def reconstruir(caminho, no):
        if no == origem:
            resultados.append(caminho[::-1])
            return

        for p in pais.get(no, []):
            reconstruir(caminho + [p], p)

    reconstruir([destino], destino)

    return [c for c in resultados]


# DFS — busca em profundidade pra encontrar TODOS os caminhos
def todos_caminhos_ate_limite(grafo, origem, destino, max_arestas=8):
    if origem not in grafo.adj or destino not in grafo.adj:
        return []
    #se algum ator não existe, retorna vazio.

    resultados = []
    # guarda todos os caminhos validos encontrados

    visitados = set([origem])
    #não entrar em loop.

    caminho = [origem]

    def dfs(no):
        if len(caminho) - 1 > max_arestas:
            return

        if no == destino:
            resultados.append(caminho.copy())
            return
        #salva uma copia do caminho atual nos resultados

        for vizinho in grafo.adj[no]:
            if vizinho in visitados:
                continue
            visitados.add(vizinho)
            caminho.append(vizinho)
            dfs(vizinho)
            caminho.pop()
            visitados.remove(vizinho)

    dfs(origem)
    return resultados
    #devolve todos os caminhos encontrados