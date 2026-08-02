LARGURA=50
def norte():
    print('Voce foi para riacho,mais ouvindo uma criança pendindo ajuda')
    ajuda=input('ajuda S/N?\n>>> ').strip().lower()
    if ajuda =='n':
        print('Você perdeu,Comece tudo outra vez!!')
    else:
        ajuda == 's'
        print(
        'Obrigado por me salvar senhor,cair no Rio ' \
        'porque um lobo estava perseguindo,a minha mãe me jogou' \
        'no Rio para me salvar mas o lobo pegou a minha mãe'
        '='*LARGURA,
        
        )

    return 
def leste():
    print(
        'Você foi até o penhasco, uma aranha gigante chegou e te matou!!',
        'voce chegou muito cedo'
        'Você perdeu, comece tudo outra vez!!',
        sep='\n'
    ) 
print('='*LARGURA,
    'Seja Bem-Vindo'.center(LARGURA),
    'O Jogo em texto'.center(LARGURA),
    sep='\n' )
print('='*LARGURA,
     'você está em um floresta com um espada'.center(LARGURA),
     '='*LARGURA,
    sep='\n'
    )
certa='montanha'
while True:
    '='*LARGURA,
    resposta=input('o que você fazer?\n>>>').lower().strip()
    if resposta in certa:
        print(
            'você subir a montanha')
        break
    else:
        print('você error,comece tudo de novo!!')
print( '='*LARGURA,
    'voce tem tres direção:',
    '='*LARGURA,
    'º O Sul fica na montanha',
    'º O Norte Tem um Riacho',
    'º O Leste Tem um penhasco',
    '='*LARGURA,
    sep='\n')
direcao=input('Para Onde você vai?\n>>>').lower().strip()
if direcao == 'norte':
    norte()
elif direcao == 'leste':
    leste()
else:
    direcao == 'sul'
    print('Direção inválida! Você ficou perdido na montanha e o jogo acabou.')