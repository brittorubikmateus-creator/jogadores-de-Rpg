

LARGURA = 40


def norte():
    print('Você foi para o riacho, mas ouviu uma criança pedindo ajuda')
    ajuda = input('ajuda S/N?\n>>>').strip().lower()
    if ajuda == 'n':
        print('Você perdeu, comece tudo outra vez!!')
    else:
        print(
            'Obrigado por me salvar senhor, caí no rio '
            'porque um lobo estava me perseguindo, a minha mãe me jogou '
            'no rio para me salvar, mas o lobo pegou a minha mãe'
        )
    return


def sul():
    print('Você foi para a campina e encontrou um vilarejo pacífico.')
    print('Você venceu o jogo!!')
    return


def leste():
    print(
        'Você foi até o penhasco, uma aranha gigante chegou e te matou!!',
        'Você perdeu, comece tudo outra vez!!',
        sep='\n'
    )
    return


print(
    '=' * LARGURA,
    'Seja Bem-Vindo'.center(LARGURA),
    'O Jogo de Escreda'.center(LARGURA),
    '=' * LARGURA,
    sep='\n'
)
print(
    'Você está em uma floresta com uma espada'.center(LARGURA),
    '=' * LARGURA,
    sep='\n'
)

certa = 'montanha'
while True:
    resposta = input('O que você vai fazer?\n>>>').strip().lower()
    if resposta == certa:
        print('Você subiu a montanha')
        break
    else:
        print('Você errou, tente de novo!!')

print(
    '=' * LARGURA,
    'Você tem três direções:',
    'º O Sul tem uma campina',
    'º O Norte tem um riacho',
    'º O Leste tem um penhasco',
    '=' * LARGURA,
    sep='\n'
)

direcao = input('Para onde você vai?\n>>>').strip().lower()

if direcao == 'norte':
    norte()
elif direcao == 'leste':
    leste()
elif direcao == 'sul':
    sul()
else:
    print('Direção inválida! Você ficou perdido na montanha e o jogo acabou.')