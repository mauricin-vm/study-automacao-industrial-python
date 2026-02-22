"""
Sistema de Produção - Interface Gráfica (Tkinter)
Versão GUI do sistema de controle de qualidade de peças industriais.
"""

import tkinter as tk
from tkinter import ttk, messagebox


# ──────────────────────────────────────────────
# Classe Peca
# ──────────────────────────────────────────────
class Peca:
    def __init__(self, id, peso, cor, comprimento):
        self.id = id
        self.peso = peso
        self.cor = cor.lower().strip()
        self.comprimento = comprimento
        self.aprovada, self.motivos = self.validar()

    def validar(self):
        motivos = []
        if not (95 <= self.peso <= 105):
            motivos.append("Peso fora do padrão (95g a 105g)")
        if self.cor not in ["azul", "verde"]:
            motivos.append("Cor inválida (apenas azul ou verde)")
        if not (10 <= self.comprimento <= 20):
            motivos.append("Comprimento fora do padrão (10cm a 20cm)")
        return len(motivos) == 0, motivos


# ──────────────────────────────────────────────
# Lógica do sistema
# ──────────────────────────────────────────────
class SistemaProducao:
    def __init__(self):
        self.pecas = []
        self.caixas_fechadas = []
        self.caixa_atual = []

    def cadastrar_peca(self, id, peso, cor, comprimento):
        peca = Peca(id, peso, cor, comprimento)
        self.pecas.append(peca)
        caixa_fechou = False
        if peca.aprovada:
            caixa_fechou = self._armazenar_em_caixa(peca)
        return peca, caixa_fechou

    def _armazenar_em_caixa(self, peca):
        self.caixa_atual.append(peca)
        if len(self.caixa_atual) == 10:
            self.caixas_fechadas.append(self.caixa_atual)
            self.caixa_atual = []
            return True
        return False

    def remover_peca(self, id):
        for p in self.pecas:
            if p.id == id:
                for caixa in self.caixas_fechadas:
                    if p in caixa:
                        return "caixa_fechada"
                if p in self.caixa_atual:
                    self.caixa_atual.remove(p)
                self.pecas.remove(p)
                return True
        return False

    def get_relatorio(self):
        aprovadas = [p for p in self.pecas if p.aprovada]
        reprovadas = [p for p in self.pecas if not p.aprovada]
        motivos = {}
        for p in reprovadas:
            for m in p.motivos:
                motivos[m] = motivos.get(m, 0) + 1
        return {
            "total": len(self.pecas),
            "aprovadas": len(aprovadas),
            "reprovadas": len(reprovadas),
            "motivos": motivos,
            "caixas_fechadas": len(self.caixas_fechadas),
            "caixa_atual": len(self.caixa_atual),
        }


# ──────────────────────────────────────────────
# Interface Gráfica
# ──────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Produção - Controle de Qualidade")
        self.geometry("800x550")
        self.minsize(700, 450)

        self.sistema = SistemaProducao()

        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("Aprovada.TLabel", foreground="#1b7a1b", font=("Segoe UI", 10, "bold"))
        style.configure("Reprovada.TLabel", foreground="#b91c1c", font=("Segoe UI", 10, "bold"))
        style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))
        style.configure("Info.TLabel", font=("Segoe UI", 10))

        self._build_ui()

    # ── Construção da UI ──────────────────────
    def _build_ui(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=8)

        self._build_tab_cadastro()
        self._build_tab_pecas()
        self._build_tab_caixas()
        self._build_tab_relatorio()

        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)

    # ── Aba 1: Cadastrar Peça ─────────────────
    def _build_tab_cadastro(self):
        tab = ttk.Frame(self.notebook, padding=16)
        self.notebook.add(tab, text="  Cadastrar Peça  ")

        ttk.Label(tab, text="Cadastrar Nova Peça", style="Header.TLabel").grid(
            row=0, column=0, columnspan=2, pady=(0, 16), sticky="w"
        )

        campos = [
            ("ID da peça:", "entry_id"),
            ("Peso (g):", "entry_peso"),
            ("Cor:", "combo_cor"),
            ("Comprimento (cm):", "entry_comp"),
        ]

        for i, (label, attr) in enumerate(campos, start=1):
            ttk.Label(tab, text=label).grid(row=i, column=0, sticky="w", pady=6, padx=(0, 12))
            if attr == "combo_cor":
                widget = ttk.Combobox(tab, values=["azul", "verde"], state="readonly", width=20)
                widget.set("azul")
            else:
                widget = ttk.Entry(tab, width=22)
            widget.grid(row=i, column=1, sticky="w", pady=6)
            setattr(self, attr, widget)

        btn_frame = ttk.Frame(tab)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=16, sticky="w")
        ttk.Button(btn_frame, text="Cadastrar", command=self._cadastrar).pack(side="left")
        ttk.Button(btn_frame, text="Limpar", command=self._limpar_formulario).pack(side="left", padx=(8, 0))

        self.feedback_frame = ttk.Frame(tab)
        self.feedback_frame.grid(row=6, column=0, columnspan=2, sticky="we", pady=(4, 0))
        self.lbl_feedback = ttk.Label(self.feedback_frame, text="", wraplength=500)
        self.lbl_feedback.pack(anchor="w")

        tab.columnconfigure(1, weight=1)

    def _cadastrar(self):
        id_peca = self.entry_id.get().strip()
        cor = self.combo_cor.get()
        peso_str = self.entry_peso.get().strip()
        comp_str = self.entry_comp.get().strip()

        if not id_peca:
            messagebox.showwarning("Campo obrigatório", "Informe o ID da peça.")
            return

        for p in self.sistema.pecas:
            if p.id == id_peca:
                messagebox.showwarning("ID duplicado", f"Já existe uma peça com ID '{id_peca}'.")
                return

        try:
            peso = float(peso_str)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Peso deve ser um número.")
            return

        try:
            comprimento = float(comp_str)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Comprimento deve ser um número.")
            return

        peca, caixa_fechou = self.sistema.cadastrar_peca(id_peca, peso, cor, comprimento)

        if peca.aprovada:
            self.lbl_feedback.configure(
                text=f"Peça '{id_peca}' APROVADA",
                style="Aprovada.TLabel",
            )
        else:
            motivos = "\n".join(f"  - {m}" for m in peca.motivos)
            self.lbl_feedback.configure(
                text=f"Peça '{id_peca}' REPROVADA\n{motivos}",
                style="Reprovada.TLabel",
            )

        if caixa_fechou:
            n = len(self.sistema.caixas_fechadas)
            messagebox.showinfo("Caixa Fechada", f"Caixa {n} fechada com 10 peças!")

        self._limpar_campos()

    def _limpar_campos(self):
        self.entry_id.delete(0, "end")
        self.entry_peso.delete(0, "end")
        self.entry_comp.delete(0, "end")
        self.combo_cor.set("azul")

    def _limpar_formulario(self):
        self._limpar_campos()
        self.lbl_feedback.configure(text="", style="Info.TLabel")

    # ── Aba 2: Peças Cadastradas ──────────────
    def _build_tab_pecas(self):
        tab = ttk.Frame(self.notebook, padding=16)
        self.notebook.add(tab, text="  Peças Cadastradas  ")

        ttk.Label(tab, text="Peças Cadastradas", style="Header.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 8)
        )

        cols = ("id", "peso", "cor", "comprimento", "status", "motivos")
        self.tree_pecas = ttk.Treeview(tab, columns=cols, show="headings", height=14)

        headers = {
            "id": ("ID", 80),
            "peso": ("Peso (g)", 80),
            "cor": ("Cor", 70),
            "comprimento": ("Comp. (cm)", 90),
            "status": ("Status", 90),
            "motivos": ("Motivos", 280),
        }
        for col, (heading, width) in headers.items():
            self.tree_pecas.heading(col, text=heading)
            self.tree_pecas.column(col, width=width, minwidth=50)

        self.tree_pecas.tag_configure("aprovada", foreground="#1b7a1b")
        self.tree_pecas.tag_configure("reprovada", foreground="#b91c1c")

        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=self.tree_pecas.yview)
        self.tree_pecas.configure(yscrollcommand=scrollbar.set)

        self.tree_pecas.grid(row=1, column=0, sticky="nsew")
        scrollbar.grid(row=1, column=1, sticky="ns")

        ttk.Button(tab, text="Remover Peça Selecionada", command=self._remover_peca).grid(
            row=2, column=0, sticky="w", pady=(10, 0)
        )

        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(1, weight=1)

    def _atualizar_tabela_pecas(self):
        for item in self.tree_pecas.get_children():
            self.tree_pecas.delete(item)

        for p in self.sistema.pecas:
            status = "Aprovada" if p.aprovada else "Reprovada"
            motivos = ", ".join(p.motivos) if p.motivos else "-"
            tag = "aprovada" if p.aprovada else "reprovada"
            self.tree_pecas.insert(
                "", "end",
                values=(p.id, f"{p.peso:.1f}", p.cor, f"{p.comprimento:.1f}", status, motivos),
                tags=(tag,),
            )

    def _remover_peca(self):
        sel = self.tree_pecas.selection()
        if not sel:
            messagebox.showinfo("Nenhuma seleção", "Selecione uma peça para remover.")
            return

        item = sel[0]
        id_peca = self.tree_pecas.item(item, "values")[0]

        if messagebox.askyesno("Confirmar", f"Remover peça '{id_peca}'?"):
            resultado = self.sistema.remover_peca(id_peca)
            if resultado == "caixa_fechada":
                messagebox.showwarning(
                    "Não permitido",
                    f"A peça '{id_peca}' está em uma caixa fechada e não pode ser removida.",
                )
            elif resultado:
                self._atualizar_tabela_pecas()
            else:
                messagebox.showerror("Erro", "Peça não encontrada.")

    # ── Aba 3: Caixas Fechadas ────────────────
    def _build_tab_caixas(self):
        tab = ttk.Frame(self.notebook, padding=16)
        self.notebook.add(tab, text="  Caixas Fechadas  ")

        ttk.Label(tab, text="Caixas Fechadas", style="Header.TLabel").pack(anchor="w", pady=(0, 8))

        cols = ("numero", "quantidade", "ids")
        self.tree_caixas = ttk.Treeview(tab, columns=cols, show="headings", height=10)
        self.tree_caixas.heading("numero", text="Caixa")
        self.tree_caixas.heading("quantidade", text="Qtd. Peças")
        self.tree_caixas.heading("ids", text="IDs das Peças")
        self.tree_caixas.column("numero", width=80, minwidth=50)
        self.tree_caixas.column("quantidade", width=100, minwidth=60)
        self.tree_caixas.column("ids", width=400, minwidth=100)
        self.tree_caixas.pack(fill="both", expand=True, pady=(0, 12))

        progress_frame = ttk.LabelFrame(tab, text="Caixa Atual", padding=12)
        progress_frame.pack(fill="x")

        self.lbl_caixa_atual = ttk.Label(progress_frame, text="0 / 10 peças", style="Info.TLabel")
        self.lbl_caixa_atual.pack(anchor="w")

        self.progress_caixa = ttk.Progressbar(progress_frame, maximum=10, mode="determinate", length=400)
        self.progress_caixa.pack(fill="x", pady=(4, 0))

    def _atualizar_tab_caixas(self):
        for item in self.tree_caixas.get_children():
            self.tree_caixas.delete(item)

        for i, caixa in enumerate(self.sistema.caixas_fechadas, start=1):
            ids = ", ".join(p.id for p in caixa)
            self.tree_caixas.insert("", "end", values=(f"Caixa {i}", len(caixa), ids))

        qtd = len(self.sistema.caixa_atual)
        self.progress_caixa["value"] = qtd
        self.lbl_caixa_atual.configure(text=f"{qtd} / 10 peças")

    # ── Aba 4: Relatório Final ────────────────
    def _build_tab_relatorio(self):
        tab = ttk.Frame(self.notebook, padding=16)
        self.notebook.add(tab, text="  Relatório Final  ")

        ttk.Label(tab, text="Relatório Final", style="Header.TLabel").pack(anchor="w", pady=(0, 12))

        self.relatorio_text = tk.Text(tab, height=20, width=60, font=("Consolas", 10), state="disabled",
                                      bg="#fafafa", relief="solid", borderwidth=1)
        self.relatorio_text.pack(fill="both", expand=True)

    def _atualizar_relatorio(self):
        rel = self.sistema.get_relatorio()

        linhas = [
            "=" * 42,
            "         RELATÓRIO FINAL",
            "=" * 42,
            "",
            f"  Total de peças cadastradas:  {rel['total']}",
            f"  Peças aprovadas:             {rel['aprovadas']}",
            f"  Peças reprovadas:            {rel['reprovadas']}",
            "",
            "-" * 42,
            "  Motivos de reprovação:",
            "-" * 42,
        ]

        if rel["motivos"]:
            for motivo, qtd in rel["motivos"].items():
                linhas.append(f"    - {motivo}: {qtd}")
        else:
            linhas.append("    Nenhum")

        linhas += [
            "",
            "-" * 42,
            f"  Caixas fechadas:  {rel['caixas_fechadas']}",
            f"  Caixa atual:      {rel['caixa_atual']} / 10 peças",
            "=" * 42,
        ]

        self.relatorio_text.configure(state="normal")
        self.relatorio_text.delete("1.0", "end")
        self.relatorio_text.insert("1.0", "\n".join(linhas))
        self.relatorio_text.configure(state="disabled")

    # ── Evento de troca de aba ────────────────
    def _on_tab_changed(self, event):
        idx = self.notebook.index(self.notebook.select())
        if idx == 1:
            self._atualizar_tabela_pecas()
        elif idx == 2:
            self._atualizar_tab_caixas()
        elif idx == 3:
            self._atualizar_relatorio()


# ──────────────────────────────────────────────
# Ponto de entrada
# ──────────────────────────────────────────────
if __name__ == "__main__":
    app = App()
    app.mainloop()
