# 🎬 Conexão entre Atores com Grafos (BFS)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-GUI-1f6aa5?style=for-the-badge)
![Algoritmos](https://img.shields.io/badge/Estruturas_de_Dados-Grafos_&_BFS-2ea44f?style=for-the-badge)

Aplicação desktop desenvolvida em Python que modela uma rede de filmes e elencos utilizando **Grafos** e aplica o algoritmo de **Busca em Largura (BFS - Breadth-First Search)** para descobrir o menor caminho de conexão (graus de separação) entre dois atores.

---

## 🧠 Como Funciona

1. **Modelagem em Grafo:** O sistema lê a base de dados `latest_movies.json` e estrutura os atores e filmes como vértices e arestas conectados entre si.
2. **Busca em Largura (BFS):** A partir de um ator de origem e um ator de destino informados na interface, o algoritmo percorre a rede em camadas para garantir o **caminho mais curto** entre eles.
3. **Exibição do Caminho:** A interface exibe a quantidade de graus de separação e a sequência exata de filmes e colegas de elenco que ligam os dois artistas.

---

## ✨ Funcionalidades

- **Consulta Interativa:** Busca rápida entre atores presentes na base de dados.
- **Cálculo de Menor Caminho:** Garantia de encontrar a menor distância possível entre dois vértices do grafo.
- **Interface Gráfica Moderna:** Tela desenvolvida com `CustomTkinter` para facilitar a visualização dos resultados.

---

## 📂 Estrutura do Projeto

```text
conexao-atores-grafos/
├── main.py              # Ponto de entrada e inicialização da aplicação
├── grafos.py            # Construção do grafo e implementação do algoritmo BFS
├── interface.py         # Interface gráfica do usuário (CustomTkinter)
└── latest_movies.json   # Dataset com informações de filmes e elencos
```
---

---

## 💻 Como Executar Localmente

### Pré-requisitos
- **Python 3** instalado na máquina.

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/bialboo/conexao-atores-grafos.git](https://github.com/bialboo/conexao-atores-grafos.git)
   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd conexao-atores-grafos
   ```

3. **Instale a biblioteca da interface gráfica:**
   ```bash
   pip install customtkinter
   ```

4. **Execute a aplicação:**
   ```bash
   python main.py
   ```

---

🎓 Contexto Acadêmico

Projeto desenvolvido na disciplina de Teoria dos Grafos / Estruturas de Dados do curso de Ciência da Computação (UNESC), com foco na aplicação prática de algoritmos de busca em redes reais.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/085d5e02-b33d-4139-a8f4-9db7d3362836" />
