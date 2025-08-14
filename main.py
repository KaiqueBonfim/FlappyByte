#classes de elementos do jogo
from Obstaculo import Obstaculo
from Personagem import Personagem
from Telas import Telas
from Pontuador import Pontuador

import pygame, os
from pygame.locals import *
from sys import exit

os.chdir(os.path.dirname(__file__))

#dimensões da tela
largura_tela = 1200
altura_tela = 700

#parametros iniciais do personagem
y_inicial_personagem = altura_tela / 2
x_personagem = largura_tela / 8
y_personagem = y_inicial_personagem
vy_personagem = 0
largura_personagem = 34
altura_personagem =  30

#parametros de avanço do personagem
intensidade_pulo = 300
colidindo = False

#parametros dos obstaculos
largura_cano = 120
margem_obstaculo = altura_personagem * 4

#parametros fisicos
gravidade = 1500
relogio = pygame.time.Clock()
passo_obstaculo_original = 150
passo_obstaculo_atual = passo_obstaculo_original


#parametros do jogo
rodando_partida = True
distancia_entre_obstaculos = largura_tela / 3
relogio = pygame.time.Clock() #relogio para controlar FPS e delta_t
tela_principal = pygame.display.set_mode((largura_tela, altura_tela))
fator_velocidade = 4.5
obstaculo1_foi_passado = False
obstaculo2_foi_passado = False
obstaculo3_foi_passado = False
apareceu_tela_inicial = False

#obstaculo1 = Obstaculo(largura_tela-largura_cano, largura_cano, margem_obstaculo, altura_tela, largura_tela, (0,0,0), None, None )
#obstaculo2 = Obstaculo(largura_tela-largura_cano - distancia_entre_obstaculos, largura_cano, margem_obstaculo, altura_tela, largura_tela, (0,0,0), None, None ) #esse é o obstaculo que chegará primeiro
#obstaculo3 = Obstaculo(largura_tela-largura_cano - 2 * distancia_entre_obstaculos, largura_cano, margem_obstaculo, altura_tela, largura_tela, (0,0,0), None, None ) #esse é o obstaculo que chegará primeiro

obstaculo1 = Obstaculo(largura_tela, largura_cano, margem_obstaculo, altura_tela, largura_tela)
obstaculo2 = Obstaculo(largura_tela - (distancia_entre_obstaculos), largura_cano, margem_obstaculo, altura_tela, largura_tela)
obstaculo3 = Obstaculo(largura_tela - (2 * distancia_entre_obstaculos), largura_cano, margem_obstaculo, altura_tela, largura_tela)


font_path = './fonts/Grand9K Pixel.ttf'

#inicializa o modulo principal do jogo
pygame.init()

#inicializa o modulo de sons
pygame.mixer.init()

#define o nome da janela do jogo
pygame.display.set_caption('Super Byte')

telas = Telas(font_path, 36, largura_tela, altura_tela, tela_principal)
     
#telas.tela_inicial() fica preso nesse looping

#carrega os sons do jogo
som_de_ponto = pygame.mixer.Sound(r'sound\sound\sfx_point.wav')
som_de_ponto.set_volume(0.6)
som_das_asas_batendo = pygame.mixer.Sound(r'sound\sound\sfx_wing.wav')
som_das_asas_batendo.set_volume(0.3)
som_batida_no_cano = pygame.mixer.Sound(r'sound\sound\sfx_hit.wav')
som_batida_no_cano.set_volume(0.6)
som_clique_opcoes_jogo = pygame.mixer.Sound(r'sound\sound\sfx_swooshing.wav')
som_clique_opcoes_jogo.set_volume(0.5)

personagem = Personagem(x_personagem, y_personagem, tela_principal)

placar = Pontuador(tela_principal)

tempo_inicial = pygame.time.get_ticks()

    

while rodando_partida:

    delta_t = relogio.tick(60) / 1000

    tela_principal.fill((255,255,255))

    #eventos
    for event in pygame.event.get():

        if event.type == QUIT:
            pygame.quit()
            exit()
        
        if event.type == KEYDOWN:

            if event.key == K_SPACE:
                
                personagem.pular()
                som_das_asas_batendo.play()
    
    #tela inicial do jogo
    if not apareceu_tela_inicial:
        
        telas.tela_inicial() #fica preso nesse looping
        som_clique_opcoes_jogo.play()
        relogio.tick()
        tempo_inicial = pygame.time.get_ticks()
        

        personagem.pos_y = y_inicial_personagem
        personagem.vy = 0
        
        apareceu_tela_inicial = True
        continue

    print(personagem.pos_y)
    personagem.cair(gravidade, delta_t)
    
    #limitação de movimento topo da tela
    if personagem.pos_y < 0:
        personagem.pos_y = 0
        personagem.vy = 0

    #limitação de movimento fundo da tela
    if personagem.pos_y > altura_tela - altura_personagem:
        personagem.pos_y = altura_tela - altura_personagem
        personagem.vy = 0

    #atualiza a posicao dos obstaculos
    obstaculo1.x_pos -= passo_obstaculo_atual * delta_t
    obstaculo2.x_pos -= passo_obstaculo_atual * delta_t
    obstaculo3.x_pos -= passo_obstaculo_atual * delta_t


    #teleporta para o lado direito da tela se tiver chegado ao fim
    if obstaculo3.x_pos <= -largura_cano:
        obstaculo3.teleportarParaDireita()
        obstaculo3_foi_passado = False
        #placar.aumentar()

    if obstaculo2.x_pos <= -largura_cano:
        obstaculo2.teleportarParaDireita()
        obstaculo2_foi_passado = False
        #placar.aumentar()

    if obstaculo1.x_pos <= -largura_cano:
        obstaculo1.teleportarParaDireita()
        obstaculo1_foi_passado = False
        #placar.aumentar()
    
    #desenho dos obstaculos
    obstaculo1.desenharObstaculo(tela_principal)
    obstaculo2.desenharObstaculo(tela_principal)
    obstaculo3.desenharObstaculo(tela_principal)

    #verifica se o personagem passou do obstaculo e aumenta 1 na pontuação
    if personagem.pos_x > obstaculo1.retangulo_topo.right and not obstaculo1_foi_passado:
        placar.aumentar()
        som_de_ponto.play()
        obstaculo1_foi_passado = True
    
    if personagem.pos_x > obstaculo2.retangulo_topo.right and not obstaculo2_foi_passado:
        placar.aumentar()
        som_de_ponto.play()
        obstaculo2_foi_passado = True

    if personagem.pos_x > obstaculo3.retangulo_topo.right and not obstaculo3_foi_passado:
        placar.aumentar()
        som_de_ponto.play()
        obstaculo3_foi_passado = True

    placar.desenhar()

    #testes de colisao
    if personagem.colidiu(obstaculo3):
        colidindo = True
        som_batida_no_cano.play()
    elif personagem.colidiu(obstaculo2):
        colidindo = True
        som_batida_no_cano.play()
    elif personagem.colidiu(obstaculo1):
        colidindo = True
        som_batida_no_cano.play()

    if colidindo == True:

        passo_obstaculo_atual = passo_obstaculo_original
        
        #tela de tentar de novo
        telas.tela_tentar_denovo() #fica preso nesse looping
        som_clique_opcoes_jogo.play()
        tempo_inicial = pygame.time.get_ticks()
        relogio.tick()

        obstaculo3.reiniciarPosicao(distancia_entre_obstaculos, 2)
        obstaculo2.reiniciarPosicao(distancia_entre_obstaculos, 1)
        obstaculo1.reiniciarPosicao(distancia_entre_obstaculos, 0)

        personagem.pos_y = y_inicial_personagem
        personagem.vy = 0
        placar.zerar()
        
                
        colidindo = False
    
    personagem.desenhar(tela_principal)

    tempo_decorrido_segundos = (pygame.time.get_ticks() - tempo_inicial)/1000


    passo_obstaculo_atual = passo_obstaculo_original + (1 + fator_velocidade * tempo_decorrido_segundos)
 
    pygame.display.update()