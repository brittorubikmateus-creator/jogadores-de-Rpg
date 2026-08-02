import random
import time
import sys

LARGURA = 50


def devagar(texto, delay=0.02):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def linha():
    print('=' * LARGURA)


# ---------------------------------------------------------
# PERSONAGEM
# ---------------------------------------------------------

class Personagem:
    def __init__(self, nome, vida, ataque, defesa):
        self.nome = nome
        self.vida_max = vida
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.nivel = 1
        self.xp = 0
        self.xp_prox_nivel = 20
        self.ouro = 10
        self.inventario = {'poção de cura': 2}

    def esta_vivo(self):
        return self.vida > 0

    def atacar(self, inimigo):
        dano = max(1, self.ataque - inimigo.defesa + random.randint(-2, 2))
        inimigo.vida -= dano
        return dano

    def receber_dano(self, dano):
        dano_real = max(1, dano - self.defesa)
        self.vida -= dano_real
        return dano_real

    def curar(self, quantidade):
        self.vida = min(self.vida_max, self.vida + quantidade)

    def ganhar_xp(self, quantidade):
        self.xp += quantidade
        devagar(f'\nVocê ganhou {quantidade} de XP!')
        while self.xp >= self.xp_prox_nivel:
            self.xp -= self.xp_prox_nivel
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.vida_max += 10
        self.vida = self.vida_max
        self.ataque += 3
        self.defesa += 1
        self.xp_prox_nivel = int(self.xp_prox_nivel * 1.5)
        linha()
        devagar(f'✦ VOCÊ SUBIU PARA O NÍVEL {self.nivel}! ✦')
        devagar(f'Vida máxima: {self.vida_max} | Ataque: {self.ataque} | Defesa: {self.defesa}')
        linha()

    def status(self):
        linha()
        print(f'{self.nome} — Nível {self.nivel}')
        print(f'Vida: {self.vida}/{self.vida_max}')
        print(f'Ataque: {self.ataque}  Defesa: {self.defesa}')
        print(f'XP: {self.xp}/{self.xp_prox_nivel}')
        print(f'Ouro: {self.ouro}')
        print('Inventário:', ', '.join(f'{k} x{v}' for k, v in self.inventario.items()) or 'vazio')
        linha()

    def usar_pocao(self):
        if self.inventario.get('poção de cura', 0) > 0:
            self.inventario['poção de cura'] -= 1
            self.curar(15)
            devagar('Você bebeu uma poção de cura e recuperou 15 de vida.')
            return True
        else:
            devagar('Você não tem poções de cura!')
            return False


class Inimigo:
    def __init__(self, nome, vida, ataque, defesa, xp, ouro):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp = xp
        self.ouro = ouro

    def esta_vivo(self):
        return self.vida > 0

    def atacar(self, personagem):
        dano = max(1, self.ataque + random.randint(-2, 2))
        return personagem.receber_dano(dano)


INIMIGOS = [
    lambda: Inimigo('Lobo Selvagem', 20, 6, 1, 10, 5),
    lambda: Inimigo('Bandido', 30, 8, 2, 15, 10),
    lambda: Inimigo('Aranha Gigante', 25, 10, 1, 18, 8),
    lambda: Inimigo('Esqueleto Guerreiro', 35, 9, 3, 22, 12),
]

CHEFE = lambda: Inimigo('Dragão das Sombras', 80, 14, 4, 100, 50)


# ---------------------------------------------------------
# COMBATE
# ---------------------------------------------------------

def combate(jogador, inimigo):
    linha()
    devagar(f'Um {inimigo.nome} apareceu!')
    linha()

    while jogador.esta_vivo() and inimigo.esta_vivo():
        print(f'\nSua vida: {jogador.vida}/{jogador.vida_max}   {inimigo.nome}: {inimigo.vida}')
        acao = input('[1] Atacar  [2] Usar poção  [3] Fugir\n>>> ').strip()

        if acao == '1':
            dano = jogador.atacar(inimigo)
            devagar(f'Você atacou o {inimigo.nome} causando {dano} de dano!')
        elif acao == '2':
            jogador.usar_pocao()
        elif acao == '3':
            if random.random() < 0.5:
                devagar('Você fugiu com sucesso!')
                return True
            else:
                devagar('Você não conseguiu fugir!')
        else:
            devagar('Ação inválida, você hesita e perde o turno.')

        if inimigo.esta_vivo():
            dano_recebido = inimigo.atacar(jogador)
            devagar(f'{inimigo.nome} atacou você causando {dano_recebido} de dano!')

        if not jogador.esta_vivo():
            linha()
            devagar('Você foi derrotado...')
            devagar('FIM DE JOGO')
            linha()
            sys.exit()

        if not inimigo.esta_vivo():
            linha()
            devagar(f'Você derrotou o {inimigo.nome}!')
            jogador.ouro += inimigo.ouro
            devagar(f'Você encontrou {inimigo.ouro} moedas de ouro.')
            jogador.ganhar_xp(inimigo.xp)
            linha()
            return True

    return True


# ---------------------------------------------------------
# EXPLORAÇÃO
# ---------------------------------------------------------

def explorar(jogador):
    eventos = ['inimigo', 'inimigo', 'tesouro', 'poção', 'nada']
    evento = random.choice(eventos)

    if evento == 'inimigo':
        inimigo = random.choice(INIMIGOS)()
        combate(jogador, inimigo)
    elif evento == 'tesouro':
        ouro = random.randint(5, 20)
        jogador.ouro += ouro
        devagar(f'\nVocê encontrou um baú com {ouro} moedas de ouro!')
    elif evento == 'poção':
        jogador.inventario['poção de cura'] = jogador.inventario.get('poção de cura', 0) + 1
        devagar('\nVocê encontrou uma poção de cura!')
    else:
        devagar('\nVocê caminha por um tempo, mas nada acontece.')


def loja(jogador):
    linha()
    devagar('Bem-vindo à loja!')
    print('[1] Poção de cura — 8 de ouro')
    print('[2] Sair da loja')
    escolha = input('>>> ').strip()
    if escolha == '1':
        if jogador.ouro >= 8:
            jogador.ouro -= 8
            jogador.inventario['poção de cura'] = jogador.inventario.get('poção de cura', 0) + 1
            devagar('Você comprou uma poção de cura.')
        else:
            devagar('Ouro insuficiente!')
    linha()


# ---------------------------------------------------------
# JOGO PRINCIPAL
# ---------------------------------------------------------

def introducao():
    linha()
    devagar('Seja bem-vindo(a) a'.center(LARGURA), 0.01)
    devagar('A LENDA DAS SOMBRAS'.center(LARGURA), 0.03)
    linha()
    devagar(
        'Um reino outrora próspero agora é assombrado por criaturas '
        'das trevas. Dizem que um dragão ancestral desperta nas montanhas '
        'do norte, espalhando seu poder sombrio pela terra.\n'
    )
    devagar('Você é a última esperança deste reino.\n')


def main():
    introducao()
    nome = input('Qual o nome do seu herói?\n>>> ').strip() or 'Herói'
    jogador = Personagem(nome, vida=40, ataque=10, defesa=2)

    devagar(f'\nBem-vindo(a), {jogador.nome}! Sua jornada começa agora.')

    capitulo = 1
    while True:
        linha()
        print(f'--- Capítulo {capitulo} ---')
        print('[1] Explorar')
        print('[2] Ver status')
        print('[3] Visitar a loja')
        print('[4] Enfrentar o Dragão das Sombras (chefe final)')
        print('[5] Sair do jogo')
        escolha = input('>>> ').strip()

        if escolha == '1':
            explorar(jogador)
            capitulo += 1
        elif escolha == '2':
            jogador.status()
        elif escolha == '3':
            loja(jogador)
        elif escolha == '4':
            if jogador.nivel < 3:
                devagar('\nUma voz ecoa: "Você ainda não está pronto... volte quando for mais forte."')
            else:
                dragao = CHEFE()
                venceu = combate(jogador, dragao)
                if venceu and not dragao.esta_vivo():
                    linha()
                    devagar('O Dragão das Sombras foi derrotado!')
                    devagar('A luz retorna ao reino. Você é um herói lendário!')
                    devagar('FIM — VOCÊ VENCEU O JOGO!')
                    linha()
                    sys.exit()
        elif escolha == '5':
            devagar('\nAté a próxima aventura!')
            sys.exit()
        else:
            devagar('Opção inválida.')


if __name__ == '__main__':
    main()