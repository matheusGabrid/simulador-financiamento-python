# Simulador de financiamento habitacional.
# Compara os dois sistemas mais usados no Brasil: SAC e Price.
# No SAC a parcela começa maior e vai diminuindo. Na Price ela é fixa.


def ler_valor(mensagem):
    # Aceita valor do jeito que a gente escreve aqui, tipo 300.000,00 ou 10,5.
    while True:
        texto = input(mensagem).strip().replace(" ", "")
        if "," in texto:
            texto = texto.replace(".", "").replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Digite um valor válido, por favor.")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro, por favor.")


def formatar(valor):
    # Mostra o dinheiro no formato brasileiro: R$ 1.234,56
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def simular_sac(financiado, meses, taxa_mensal):
    # No SAC a amortização é sempre a mesma, então a parcela cai com o tempo.
    amortizacao = financiado / meses
    saldo = financiado
    total_juros = 0
    parcelas = []
    for _ in range(meses):
        juros = saldo * taxa_mensal
        parcelas.append(amortizacao + juros)
        total_juros += juros
        saldo -= amortizacao
    return parcelas, total_juros


def simular_price(financiado, meses, taxa_mensal):
    # Na Price a parcela é fixa do começo ao fim.
    if taxa_mensal == 0:
        parcela = financiado / meses
    else:
        parcela = financiado * taxa_mensal / (1 - (1 + taxa_mensal) ** -meses)
    parcelas = [parcela] * meses
    total_juros = parcela * meses - financiado
    return parcelas, total_juros


def mostrar_resultado(nome, parcelas, total_juros):
    # Os bancos costumam aceitar parcela de até 30% da renda.
    renda_sugerida = parcelas[0] / 0.30
    print(f"\n--- {nome} ---")
    print(f"Primeira parcela: {formatar(parcelas[0])}")
    print(f"Última parcela:   {formatar(parcelas[-1])}")
    print(f"Total de juros:   {formatar(total_juros)}")
    print(f"Renda sugerida:   {formatar(renda_sugerida)} por mês")


def main():
    print("=== Simulador de Financiamento ===")
    valor_imovel = ler_valor("Valor do imóvel: R$ ")
    entrada = ler_valor("Valor da entrada: R$ ")
    while entrada >= valor_imovel:
        print("A entrada precisa ser menor que o valor do imóvel.")
        entrada = ler_valor("Valor da entrada: R$ ")
    anos = ler_inteiro("Prazo em anos: ")
    while anos <= 0:
        print("O prazo precisa ser maior que zero.")
        anos = ler_inteiro("Prazo em anos: ")
    taxa_anual = ler_valor("Taxa de juros ao ano (%): ")

    financiado = valor_imovel - entrada
    meses = anos * 12
    # Converte a taxa anual para mensal.
    taxa_mensal = (1 + taxa_anual / 100) ** (1 / 12) - 1

    print(f"\nValor financiado: {formatar(financiado)}")
    print(f"Prazo: {meses} meses ({anos} anos)")
    print(f"Taxa mensal: {taxa_mensal * 100:.2f}%")

    parcelas_sac, juros_sac = simular_sac(financiado, meses, taxa_mensal)
    parcelas_price, juros_price = simular_price(financiado, meses, taxa_mensal)

    mostrar_resultado("SAC", parcelas_sac, juros_sac)
    mostrar_resultado("Price", parcelas_price, juros_price)

    diferenca = abs(juros_sac - juros_price)
    if juros_sac < juros_price:
        print(f"\nNo fim das contas, o SAC sai {formatar(diferenca)} mais barato em juros.")
    elif juros_price < juros_sac:
        print(f"\nNo fim das contas, a Price sai {formatar(diferenca)} mais barata em juros.")
    else:
        print("\nOs dois sistemas dão o mesmo total de juros.")


if __name__ == "__main__":
    main()
