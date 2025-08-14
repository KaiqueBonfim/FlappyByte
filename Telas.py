import pygame
from pygame.locals import *
from sys import exit

relogio = pygame.time.Clock()


class Telas:

    def __init__(self, font_path, font_size, largura_tela_principal, altura_tela_princial, superficie_tela_principal):

        self.font_path = font_path
        self.font_size = font_size
        self.largura_tela_principal = largura_tela_principal
        self.altura_tela_princial = altura_tela_princial
        self.superficie_tela_principal = superficie_tela_principal

    def getSuperficieTelaPrincipal(self):
        return self.superficie_tela_principal
    
    def getLarguraTelaPrincipal(self):
        return self.largura_tela_principal

    def getAlturaTelaPrincipal(self):
        return self.altura_tela_princial
    
    def getFontPath(self):
        return self.font_path

    def getFontSize(self):
        return self.font_size
    
    def setLarguraTelaPrincipal(self, largura):
        self.largura_tela_principal = largura
    
    def setAlturaTelaPrincipal(self, altura):
        self.altura_tela_princial = altura

    def tela_inicial(self):

        largura_tela_principal = self.getLarguraTelaPrincipal()
        altura_tela_principal = self.getAlturaTelaPrincipal()
        tela_principal = self.getSuperficieTelaPrincipal()

        font_path = self.getFontPath()
        font_size = self.getFontSize()

        fonte = pygame.font.Font(font_path, font_size)

        largura_botao = 300
        altura_botao = 70
        x_botao = (largura_tela_principal - largura_botao) // 2
        y_botao = (altura_tela_principal - altura_botao) // 2
        botao = pygame.Rect(x_botao, y_botao, largura_botao, altura_botao)
    
        esperando_clique = True

        while esperando_clique:

            tela_principal.fill((200,200,200))

            texto = fonte.render("INICIAR NOVO JOGO", True, (150,150,150))
            pygame.draw.rect(tela_principal, (0,120,250), botao)
            tela_principal.blit(texto, (x_botao + 20, y_botao + 20))

            for event in pygame.event.get():

                if event.type == QUIT:
                    pygame.quit()
                    exit()

                if event.type == MOUSEBUTTONDOWN:

                    if botao.collidepoint(event.pos):
                        esperando_clique = False #Sai do loop e comeca o jogo
                        
            pygame.display.update()
        
        relogio.tick()
    
    def tela_tentar_denovo(self):

        largura_tela_principal = self.getLarguraTelaPrincipal()
        altura_tela_principal = self.getAlturaTelaPrincipal()
        tela_principal = self.getSuperficieTelaPrincipal()

        font_path = self.getFontPath()
        font_size = self.getFontSize()

        fonte = pygame.font.Font(font_path, font_size)

        largura_botao = 300
        altura_botao = 70
        x_botao = (largura_tela_principal - largura_botao) // 2
        y_botao = (altura_tela_principal - altura_botao) // 2

        botao_tentar_de_novo = pygame.Rect(x_botao, y_botao, largura_botao, altura_botao)

        esperando_clique = True

        while(esperando_clique):

            tela_principal.fill((200,200,200))

            texto_morreu = fonte.render("VOCE MORREU", True, (150,150,150))
            tela_principal.blit(texto_morreu, (x_botao + 20, y_botao - 100))


            texto_tentar_de_novo = fonte.render("TENTAR DE NOVO", True, (150,150,150))

            pygame.draw.rect(tela_principal, (0,120,250), botao_tentar_de_novo)

            tela_principal.blit(texto_tentar_de_novo, (x_botao + 20, y_botao + 20))

            for event in pygame.event.get():

                if event.type == QUIT:
                    pygame.quit()
                    exit()
                
                if event.type == MOUSEBUTTONDOWN:

                    if botao_tentar_de_novo.collidepoint(event.pos):

                        esperando_clique = False

            pygame.display.update()

        relogio.tick()





    