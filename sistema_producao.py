# sistema_producao.py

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


class SistemaProducao:
    def __init__(self):
        self.pecas = []
        self.caixas_fechadas = []
        self.caixa_atual = []

    # --------------------------
    # Cadastro de peça
    # --------------------------
    def cadastrar_peca(self):
        try:
            id = input("ID da peça: ")
            peso = float(input("Peso (g): "))
            cor = input("Cor: ")
            comprimento = float(input("Comprimento (cm): "))

            peca = Peca(id, peso, cor, comprimento)
            self.pecas.append(peca)

            if peca.aprovada:
                self._armazenar_em_caixa(peca)
                print("\nPeça APROVADA")
            else:
                print("\nPeça REPROVADA")
                print("Motivos:", ", ".join(peca.motivos))

        except ValueError:
            print("Erro: valores inválidos.")

    # --------------------------
    # Armazenamento em caixas
    # --------------------------
    def _armazenar_em_caixa(self, peca):
        self.caixa_atual.append(peca)

        if len(self.caixa_atual) == 10:
            self.caixas_fechadas.append(self.caixa_atual)
            print(f"Caixa fechada com {len(self.caixa_atual)} peças.")
            self.caixa_atual = []

    # --------------------------
    # Listar peças
    # --------------------------
    def listar_pecas(self):
        aprovadas = [p for p in self.pecas if p.aprovada]
        reprovadas = [p for p in self.pecas if not p.aprovada]

        print("\n--- PEÇAS APROVADAS ---")
        if not aprovadas:
            print("Nenhuma")
        for p in aprovadas:
            print(f"ID: {p.id}")

        print("\n--- PEÇAS REPROVADAS ---")
        if not reprovadas:
            print("Nenhuma")
        for p in reprovadas:
            print(f"ID: {p.id} -> {', '.join(p.motivos)}")

    # --------------------------
    # Remover peça
    # --------------------------
    def remover_peca(self):
        id = input("Digite o ID da peça para remover: ")
        for p in self.pecas:
            if p.id == id:
                # Não permitir remoção de peça em caixa fechada
                for caixa in self.caixas_fechadas:
                    if p in caixa:
                        print("Essa peça está em uma caixa fechada e não pode ser removida.")
                        return
                if p in self.caixa_atual:
                    self.caixa_atual.remove(p)
                self.pecas.remove(p)
                print("Peça removida com sucesso.")
                return
        print("Peça não encontrada.")

    # --------------------------
    # Listar caixas fechadas
    # --------------------------
    def listar_caixas(self):
        if not self.caixas_fechadas:
            print("Nenhuma caixa fechada ainda.")
            return

        print("\n--- CAIXAS FECHADAS ---")
        for i, caixa in enumerate(self.caixas_fechadas, start=1):
            print(f"Caixa {i}: {len(caixa)} peças")

    # --------------------------
    # Relatório final
    # --------------------------
    def relatorio_final(self):
        aprovadas = [p for p in self.pecas if p.aprovada]
        reprovadas = [p for p in self.pecas if not p.aprovada]

        motivos = {}
        for p in reprovadas:
            for m in p.motivos:
                motivos[m] = motivos.get(m, 0) + 1

        print("\n===== RELATÓRIO FINAL =====")
        print(f"Total de peças aprovadas: {len(aprovadas)}")
        print(f"Total de peças reprovadas: {len(reprovadas)}")

        print("\nMotivos de reprovação:")
        if not motivos:
            print("Nenhum")
        for motivo, qtd in motivos.items():
            print(f"- {motivo}: {qtd}")

        print(f"\nTotal de caixas fechadas: {len(self.caixas_fechadas)}")


# --------------------------
# Menu interativo
# --------------------------

def menu():
    sistema = SistemaProducao()

    while True:
        print("""
1. Cadastrar nova peça
2. Listar peças aprovadas/reprovadas
3. Remover peça cadastrada
4. Listar caixas fechadas
5. Gerar relatório final
0. Sair
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            sistema.cadastrar_peca()
        elif opcao == "2":
            sistema.listar_pecas()
        elif opcao == "3":
            sistema.remover_peca()
        elif opcao == "4":
            sistema.listar_caixas()
        elif opcao == "5":
            sistema.relatorio_final()
        elif opcao == "0":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()