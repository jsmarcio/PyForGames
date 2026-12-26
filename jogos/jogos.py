try:
    from . import forca, adivinhacao
except ImportError:
    import forca
    import adivinhacao


def escolhe_jogo():
    print("*********************************")
    print("*******Escolha o seu jogo!*******")
    print("*********************************")

    print("(1) Forca (2) Adivinhação")

    jogo = None
    while jogo not in (1, 2):
        try:
            jogo = int(input("Qual jogo? "))
        except ValueError:
            print("Digite 1 ou 2.")

    if jogo == 1:
        print("Jogando forca")
        forca.jogar()
    elif jogo == 2:
        print("Jogando adivinhação")
        adivinhacao.jogar()


if __name__ == "__main__":
    escolhe_jogo()
