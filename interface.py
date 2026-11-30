import customtkinter as ctk
from tkinter import messagebox
from grafos import bfs_caminhos_minimos, todos_caminhos_ate_limite

class AutocompleteEntry(ctk.CTkFrame):
    def __init__(self, master, atores: list, placeholder: str = ""):
        super().__init__(master, fg_color="transparent")
        self.master_widget = master
        self.atores = sorted(atores)
        #ordem alfabetica

        self.dropdown = None
        self._after_id = None

        self.entry = ctk.CTkEntry(
            self,
            placeholder_text=placeholder,
            height=45,
            fg_color="#0f172a",
            border_color="#334155",
            corner_radius=10,
            font=ctk.CTkFont(size=14),
        )
        self.entry.pack(fill="x")
        self.entry.bind("<KeyRelease>", self._ao_digitar)
        self.entry.bind("<FocusOut>", self._ao_perder_foco) #sai quando clica em outro campo
        self.entry.bind("<Escape>", lambda e: self._fechar_dropdown())

    def get(self):
        return self.entry.get()

    def set(self, valor):
        self.entry.delete(0, "end")
        self.entry.insert(0, valor)
        self._fechar_dropdown()

    def _ao_digitar(self, event=None):
        if event and event.keysym in ("Up", "Down", "Return", "Tab"):
            return

        if self._after_id:
            self.after_cancel(self._after_id)

        self._after_id = self.after(150, self._atualizar_dropdown)

    def _atualizar_dropdown(self):
        texto = self.entry.get().strip().lower()

        if len(texto) < 2:
            self._fechar_dropdown()
            return
        #menos de 2 letras n aparece a lista

        sugestoes = [a for a in self.atores if texto in a.lower()][:20]
        #max 20 atores

        if not sugestoes:
            self._fechar_dropdown()
            return

        self._fechar_dropdown()
        self.update_idletasks()
        x = self.winfo_rootx() - self.master_widget.winfo_rootx()
        y = self.winfo_rooty() - self.master_widget.winfo_rooty() + self.winfo_height() + 2
        w = self.winfo_width()
        
        self.dropdown = ctk.CTkScrollableFrame(
            self.master_widget,
            fg_color="#1e293b",
            border_color="#8b5cf6",
            border_width=1,
            corner_radius=8,
            width=w - 12,
            height=200,
        )

        for ator in sugestoes:
            btn = ctk.CTkButton(
                self.dropdown,
                text=ator,
                anchor="w",
                fg_color="transparent",
                hover_color="#334155",
                text_color="#f8fafc",
                font=ctk.CTkFont(size=13),
                height=32,
                command=lambda a=ator: self.set(a),
            )
            btn.pack(fill="x", padx=4, pady=1)

        self.dropdown.place(x=x, y=y)
        self.dropdown.lift()

    def _fechar_dropdown(self):
        if self.dropdown is not None:
            self.dropdown.place_forget()
            self.dropdown.destroy()
            self.dropdown = None

    def _ao_perder_foco(self, event=None):
        self.after(200, self._fechar_dropdown)



class AppGrafo(ctk.CTk):
    def __init__(self, grafo):
        super().__init__()
        # inicializa a janela
        self.title("8 Graus de Network")
        self.geometry("900x700")
        ctk.set_appearance_mode("dark")
        self.configure(fg_color="#0f172a")
        self.grafo = grafo
        self.atores = sorted(
            no for no in grafo.adj.keys() if not no.startswith("MOVIE:")
        )
        # extrai só os atores do grafo, alimenta o autocomplete
        # sorted() = ordena em ordem alfabética
        self.criar_interface()

    def criar_interface(self):
        self.main_frame = ctk.CTkFrame(self, fg_color="#1e293b", corner_radius=20)
        self.main_frame.pack(pady=30, padx=30, fill="both", expand=True)

        self.label_titulo = ctk.CTkLabel(
            self.main_frame,
            text="8 GRAUS DE NETWORK",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#8b5cf6",
        )
        self.label_titulo.pack(pady=(25, 20))

        self.entrada_origem = AutocompleteEntry(
            self.main_frame,
            atores=self.atores,
            placeholder="Ator de Origem...",
        )
        self.entrada_origem.pack(fill="x", padx=50, pady=10)

        self.entrada_destino = AutocompleteEntry(
            self.main_frame,
            atores=self.atores,
            placeholder="Ator de Destino...",
        )
        self.entrada_destino.pack(fill="x", padx=50, pady=10)


        self.btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=50, pady=20)

        #botão Caminho Mínimo
        self.btn_min = ctk.CTkButton(
            self.btn_frame,
            text="Caminho Mínimo",
            command=self.minimo,
            fg_color="#8b5cf6",
            hover_color="#7c3aed",
            height=45,
            font=ctk.CTkFont(weight="bold"),
        )
        self.btn_min.pack(side="left", fill="x", expand=True, padx=(0, 10))

        #botão Todos os Caminhos
        self.btn_todos = ctk.CTkButton(
            self.btn_frame,
            text="Todos os Caminhos",
            command=self.todos,
            fg_color="#3b82f6",
            hover_color="#2563eb",
            height=45,
            font=ctk.CTkFont(weight="bold"),
        )
        self.btn_todos.pack(side="left", fill="x", expand=True, padx=(10, 0))

        #caixa de resultado
        self.caixa = ctk.CTkTextbox(
            self.main_frame,
            fg_color="#0f172a",
            border_color="#8b5cf6",
            border_width=2,
            corner_radius=15,
            font=ctk.CTkFont(family="Consolas", size=14),
            text_color="#f8fafc",
        )
        self.caixa.pack(fill="both", expand=True, padx=50, pady=(10, 30))


    #butoes
    def minimo(self):
        self.buscar("min")

    def todos(self):
        self.buscar("all")

    def limpar_nome_filme(self, item):
        #tira o "movie" e "id" so fica o nome do filme p ficar bonito

        if item.startswith("MOVIE:"):
            partes = item.split(":", 2)

            if len(partes) >= 3:
                return f"🎬 {partes[2]}"

        return item

    def buscar(self, modo):
        origem = self.entrada_origem.get().strip()
        destino = self.entrada_destino.get().strip()

        if not origem or not destino:
            messagebox.showwarning("Erro", "Por favor, digite os dois atores.")
            return

        self.caixa.delete("1.0", "end")
        self.caixa.insert("end", "🔍 Analisando o grafo...\n\n")

        if modo == "min":
            caminhos = bfs_caminhos_minimos(self.grafo, origem, destino)
            titulo_res = "MENOR CONEXÃO ENCONTRADA"
        else:
            caminhos = todos_caminhos_ate_limite(self.grafo, origem, destino)
            titulo_res = "MÚLTIPLAS CONEXÕES (ATÉ 8 GRAUS)"

        self.caixa.delete("1.0", "end")

        if not caminhos:
            self.caixa.insert("end", "❌ Relacionamento não encontrado em até 8 graus.")
            return

        self.caixa.insert("end", f"=== {titulo_res} ===\n\n")
        #cabeçalho do resultado

        for i, caminho in enumerate(caminhos, 1):
            caminho_bonito = [self.limpar_nome_filme(no) for no in caminho]
            #nomes de filmes ficam com 🎬

            graus = len(caminho) - 1
            # calcula o grau de separação.
            # cada aresta = 1 grau
            # ex: [Tom Holland, Spider-Man, Zendaya] = 2 arestas = 2 graus

            self.caixa.insert("end", f"OPÇÃO {i} ({graus} graus de separação):\n")
            self.caixa.insert("end", " ➔ ".join(caminho_bonito) + "\n")
            # join() une os itwns com " ➔ " entre eles

            self.caixa.insert("end", "-" * 50 + "\n\n")
            #separa os rsultados