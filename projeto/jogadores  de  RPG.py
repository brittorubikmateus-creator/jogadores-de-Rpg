jogadores_rpg = [
     {"usuario": "mateus",'senha':1234567, "personagem": "Eldrin", "classe": "Mago", "nivel": 15},
    {"usuario": "shadow_blade", "senha": "hashed_pass_2", "personagem": "Kaelath", "classe": "Ladino", "nivel": 12},
    {"usuario": "iron_wall", "senha": "hashed_pass_3", "personagem": "Thorgar", "classe": "Guerreiro", "nivel": 14},
    {"usuario": "holy_light", "senha": "hashed_pass_4", "personagem": "Lyra", "classe": "Clérigo", "nivel": 10},
    {"usuario": "nature_child", "senha": "hashed_pass_5", "personagem": "Sariel", "classe": "Druida", "nivel": 11},
    {"usuario": "beast_master", "senha": "hashed_pass_6", "personagem": "Rexxar", "classe": "Caçador", "nivel": 13},
    {"usuario": "fire_born", "senha": "hashed_pass_7", "personagem": "Ignis", "classe": "Feiticeiro", "nivel": 9},
    {"usuario": "dark_knight", "senha": "hashed_pass_8", "personagem": "Malakar", "classe": "Paladino", "nivel": 16},
    {"usuario": "swift_arrow", "senha": "hashed_pass_9", "personagem": "Legolas", "classe": "Arqueiro", "nivel": 8},
    {"usuario": "song_weaver", "senha": "hashed_pass_10", "personagem": "Melodia", "classe": "Bardo", "nivel": 7},
    {"usuario": "shadow_weaver", "senha": "hashed_pass_11", "personagem": "Vesper", "classe": "Bruxo", "nivel": 11},
    {"usuario": "stone_fist", "senha": "hashed_pass_12", "personagem": "Grog", "classe": "Bárbaro", "nivel": 15},
    {"usuario": "silent_step", "senha": "hashed_pass_13", "personagem": "Yuki", "classe": "Monge", "nivel": 12},
    {"usuario": "shield_maiden", "senha": "hashed_pass_14", "personagem": "Brunhilde", "classe": "Valquíria", "nivel": 14},
    {"usuario": "starlight", "senha": "hashed_pass_15", "personagem": "Astra", "classe": "Astrólogo", "nivel": 6}
 ]
usuario,senha,personagem,classe,nivel = jogadores_rpg[0]
#o menu:      
print('=' * 50,
    'as opiçãos são:',
    '1: ' 'ver o seu status aual',
    '2: ' 'criar novo cadastro para outro usuario',
    '=' * 50,
    sep='\n'
    )
#para usuarrio fazer a chack-in:
def logen():
    while True:
      logen=input('digite seu usuarrio:')
      senhas=float(input('sua senha:'))
      if usuario == logen and senhas == senha:
         print('usuarrio ou senha está incorreda!!!')    
      else:
        print(f'seja bem-vindo {logen}!!!')   
        break

## cadastro 
def cadastro():
    nome=input('digite um usuario:')
    novo_senha= input('Digite a senha:')
    confirme=input('confirme sua senha:')
    if novo_senha !=confirme:
        print('digito corretamente!!!')
    else:    
     personagem = input('Nome do Personagem: ')
     classe = input('Classe do Personagem: ')
     novo_jogador = {
        "usuario": nome,
        "senha":novo_senha,
        "personagem": personagem,
        "classe": classe,
        }
     
    jogadores_rpg.append({novo_jogador["personagem"]})
    print("Cadastro realizado com sucesso!")
    print(f'seja bem-vindo {personagem},vocé Começou Nevil 1,boa sorte!!!')
    return
menu =float(input('Escolha uma opção:'))  
if menu == 2:
    cadastro()
elif menu == 1:
    logen()
else:
    print('Opção inválida! Tente novamente.')    