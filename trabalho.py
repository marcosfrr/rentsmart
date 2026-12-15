import csv


class Imovel:
    def __init__(self, quartos, vagas=0):
        self.quartos = quartos
        self.vagas = vagas

    def nome_categoria(self):
        return "Imóvel"

    def calcular_valor_base(self):
        return 0.0

    def calcular_adicionais(self):
        return 0.0

    def calcular_aluguel_mensal(self, possui_criancas):
        total = self.calcular_valor_base() + self.calcular_adicionais()
        return 0.0, round(total, 2)


class Apartamento(Imovel):
    def nome_categoria(self):
        if self.quartos == 2:
            return "Apartamento (2 quartos)"
        return "Apartamento (1 quarto)"

    def calcular_valor_base(self):
        return 700.0

    def calcular_adicionais(self):
        adicional = 0.0
        if self.quartos == 2:
            adicional += 200.0
        if self.vagas >= 1:
            adicional += 300.0
        return adicional

    def calcular_aluguel_mensal(self, possui_criancas):
        subtotal = self.calcular_valor_base() + self.calcular_adicionais()
        desconto = 0.0
        # Se não tiver crianças, aplica 5% de desconto sobre o aluguel
        if not possui_criancas:
            desconto = round(subtotal * 0.05, 2)
        aluguel_final = round(subtotal - desconto, 2)
        return desconto, aluguel_final


class Casa(Imovel):
    def nome_categoria(self):
        if self.quartos == 2:
            return "Casa (2 quartos)"
        return "Casa (1 quarto)"

    def calcular_valor_base(self):
        return 900.0

    def calcular_adicionais(self):
        adicional = 0.0
        if self.quartos == 2:
            adicional += 250.0
        if self.vagas >= 1:
            adicional += 300.0
        return adicional


class Estudio(Imovel):
    def __init__(self, vagas=0):
        super().__init__(quartos=1, vagas=vagas)

    def nome_categoria(self):
        return "Estúdio"

    def calcular_valor_base(self):
        return 1200.0

    def calcular_adicionais(self):
        if self.vagas <= 0:
            return 0.0
        # Até 2 vagas custa R$ 250; acima disso, cada vaga extra custa R$ 60
        if self.vagas <= 2:
            return 250.0
        vagas_extras = self.vagas - 2
        return 250.0 + (vagas_extras * 60.0)


class ContratoLocacao:
    def __init__(self, cliente, imovel, possui_criancas, parcelas_contrato):
        if parcelas_contrato < 1 or parcelas_contrato > 5:
            raise ValueError("O parcelamento deve ser de 1 a 5 vezes.")
        self.cliente = cliente.strip() if cliente.strip() else "Cliente"
        self.imovel = imovel
        self.possui_criancas = possui_criancas
        self.parcelas_contrato = parcelas_contrato
        self.taxa_contratual = 2000.0

    def valor_parcela_contrato(self):
        return round(self.taxa_contratual / self.parcelas_contrato, 2)

    def gerar_resumo(self):
        base = self.imovel.calcular_valor_base()
        adicionais = self.imovel.calcular_adicionais()
        desconto, aluguel_mensal = self.imovel.calcular_aluguel_mensal(self.possui_criancas)
        parcela = self.valor_parcela_contrato()

        resumo = [
            "\n=== ORÇAMENTO RENTSMART - R.M IMÓVEIS ===",
            f"Cliente: {self.cliente}",
            f"Imóvel: {self.imovel.nome_categoria()} | Vagas: {self.imovel.vagas}",
            f"Possui crianças: {'Sim' if self.possui_criancas else 'Não'}",
            "--- Aluguel Mensal ---",
            f"Valor base: R$ {base:.2f}",
            f"Adicionais: R$ {adicionais:.2f}",
            f"Desconto: R$ {desconto:.2f}",
            f"Aluguel mensal final: R$ {aluguel_mensal:.2f}",
            "--- Taxa Contratual (Separada do Aluguel) ---",
            f"Taxa contratual total: R$ {self.taxa_contratual:.2f}",
            f"Parcelamento: {self.parcelas_contrato}x de R$ {parcela:.2f}",
            "=========================================",
        ]
        return "\n".join(resumo)

    def exportar_projecao_12_meses(self, nome_arquivo="projecao_12_meses.csv"):
        _, aluguel_mensal = self.imovel.calcular_aluguel_mensal(self.possui_criancas)
        valor_parcela = self.valor_parcela_contrato()

        with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow([
                "mes",
                "aluguel_mensal",
                "parcela_taxa_contratual",
                "desembolso_total_mes",
            ])

            for mes in range(1, 13):
                if mes <= self.parcelas_contrato:
                    parcela_mes = valor_parcela
                else:
                    parcela_mes = 0.0
                total_mes = round(aluguel_mensal + parcela_mes, 2)
                escritor.writerow([
                    mes,
                    f"{aluguel_mensal:.2f}",
                    f"{parcela_mes:.2f}",
                    f"{total_mes:.2f}",
                ])

        return nome_arquivo


def ler_opcao(mensagem, opcoes_validas):
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in opcoes_validas:
            return resposta
        print("Opção inválida. Tente novamente.")


def ler_numero(mensagem, minimo, maximo=None):
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo and (maximo is None or numero <= maximo):
                return numero
        if maximo is not None:
            print(f"Digite um número entre {minimo} e {maximo}.")
        else:
            print(f"Digite um número maior ou igual a {minimo}.")


def montar_imovel():
    print("\nEscolha o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    tipo = ler_opcao("Opção (1, 2 ou 3): ", {"1", "2", "3"})

    if tipo == "1":
        quartos = ler_numero("Quantos quartos (1 ou 2)? ", 1, 2)
        vagas = ler_numero("Deseja vaga de garagem? (0 = não, 1 = sim): ", 0, 1)
        return Apartamento(quartos=quartos, vagas=vagas)

    if tipo == "2":
        quartos = ler_numero("Quantos quartos (1 ou 2)? ", 1, 2)
        vagas = ler_numero("Deseja vaga de garagem? (0 = não, 1 = sim): ", 0, 1)
        return Casa(quartos=quartos, vagas=vagas)

    vagas = ler_numero("Quantas vagas de estacionamento deseja? ", 0)
    return Estudio(vagas=vagas)


def main():
    print("=== RENTSMART - SISTEMA DE ORÇAMENTO DE LOCAÇÃO ===")
    cliente = input("Nome do cliente: ")
    imovel = montar_imovel()

    resposta_criancas = ler_opcao("O cliente possui crianças? (s/n): ", {"s", "n"})
    possui_criancas = resposta_criancas == "s"

    parcelas = ler_numero(
        "Em quantas vezes deseja parcelar a taxa de R$ 2.000,00 (1 a 5)? ",
        1,
        5,
    )

    contrato = ContratoLocacao(
        cliente=cliente,
        imovel=imovel,
        possui_criancas=possui_criancas,
        parcelas_contrato=parcelas,
    )

    print(contrato.gerar_resumo())
    arquivo = contrato.exportar_projecao_12_meses()
    print(f"Arquivo '{arquivo}' gerado com sucesso!")


if __name__ == "__main__":
    main()
