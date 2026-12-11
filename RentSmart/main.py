from imoveis import Imovel
from orcamento import Orcamento


def ler_numero(mensagem, minimo, maximo=None):
    while True:
        try:
            numero = int(input(mensagem))
            if numero >= minimo:
                if maximo is None or numero <= maximo:
                    return numero
            print("Opção inválida. Tente novamente.")
        except ValueError:
            print("Digite um número inteiro.")


def main():
    print("RENTSMART - R.M IMÓVEIS")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")

    opcao = ler_numero("Escolha o imóvel: ", 1, 3)
    tipos = ["Apartamento", "Casa", "Estúdio"]
    tipo = tipos[opcao - 1]

    quartos = 0
    vagas = 0
    criancas = False

    if tipo != "Estúdio":
        quartos = ler_numero("Quantidade de quartos (1 ou 2): ", 1, 2)

    garagem = ler_numero("Deseja garagem? (1 - Sim / 2 - Não): ", 1, 2)
    if garagem == 1:
        if tipo == "Estúdio":
            print("O pacote inicial possui duas vagas por R$ 250,00.")
            extras = ler_numero("Quantas vagas adicionais deseja? ", 0)
            vagas = 2 + extras
        else:
            vagas = 1

    if tipo == "Apartamento":
        resposta = ler_numero("Possui crianças? (1 - Sim / 2 - Não): ", 1, 2)
        if resposta == 1:
            criancas = True

    print("Taxa contratual: R$ 2.000,00")
    parcelas = ler_numero("Em quantas parcelas deseja pagar? (1 a 5): ", 1, 5)

    imovel = Imovel(tipo, quartos, vagas, criancas)
    orcamento = Orcamento(imovel, parcelas)
    orcamento.exibir_resumo()

    try:
        orcamento.gerar_csv()
        print("\nArquivo projecao.csv gerado com sucesso.")
    except OSError:
        print("\nNão foi possível gerar o arquivo CSV.")


if __name__ == "__main__":
    main()
