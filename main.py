import json
import os
from grafos import Grafo
from interface import AppGrafo

def carregar_grafo(caminho_json):
    grafo = Grafo()
    #cria um grafo vazio

    with open(caminho_json, "r", encoding="utf-8") as f:
        filmes = json.load(f)
    #pega os filmes je json

    for filme in filmes:
        id_filme = filme.get("id")
        titulo = filme.get("title", "").strip()
        no_filme = f"MOVIE:{id_filme}:{titulo}"
        #identificador do filme: "MOVIE:123:Titulo do Filme"

        grafo.adicionar_no(no_filme)
        #registra o filme no grafo

        for ator in filme.get("cast", []):
            nome_ator = ator.strip()
            grafo.adicionar_no(nome_ator)
            grafo.adicionar_aresta(no_filme, nome_ator)

    return grafo


if __name__ == "__main__":
    caminho = os.path.join(os.path.dirname(__file__), "latest_movies.json")
    grafo = carregar_grafo(caminho)
    app = AppGrafo(grafo)
    app.mainloop()
    # inicia o loop principal da interface