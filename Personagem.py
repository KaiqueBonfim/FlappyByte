import pygame
caminho_sprite = 'images/byte_going_straight.png'

class Personagem:
#personagem.DesenharPersonagem(tela_principal)
    GRAVIDADE = 3
    FORCA_PULO = -400

    def __init__(self, pos_x, pos_y, tela, largura=34, altura=24, vy=0):

        self.pos_x = pos_x
        self.pos_y = pos_y
        self.vy = vy
        self.tela_rect = tela.get_rect()
        self.rect = pygame.Rect(pos_x, pos_y, largura, altura)
        self.perso_imagem = pygame.image.load(caminho_sprite).convert_alpha()
    

    def pular(self):
        self.vy = self.FORCA_PULO

    def cair(self, gravidade, delta_t):
        self.vy = self.vy + (gravidade * delta_t)
        self.pos_y = self.pos_y + (self.vy * delta_t)
        self.rect.y = self.pos_y

    def desenhar(self, tela_principal):
        tela_principal.blit(self.perso_imagem, self.rect)


    def get_mask(self):
        return pygame.mask.from_surface(self.imagem)

    def colidiu(self, obstaculo):

        rect_sup = obstaculo.getObstaculoTopo()

        rect_inf = obstaculo.getObstaculoBaixo()

        personagem_rect = pygame.Rect(self.pos_x, self.pos_y, 34, 24)

        #mask_passaro = self.get_mask()
        #mask_obstaculo = obstaculo.get_mask()
        #offset = (obstaculo.rect.x - self.rect.x, obstaculo.rect.y - self.rect.y)

        #if mask_passaro.overlap(mask_obstaculo, offset):
        #    return True
        #return False

        if personagem_rect.colliderect(rect_sup) or personagem_rect.colliderect(rect_inf):
            return True
        else:
            return False
