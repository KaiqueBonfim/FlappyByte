import pygame
import random

class Coletaveis (pygame.sprite.Sprite):


    def __init__(self, x, y):
        super().__init__()
       
        self.type = self.get_random_type()
        self.image = self.get_image()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 4
        self.score = self.get_score()


    def gerador_de_item(self):


        types = ['coração', 'timelapse', 'invencivel']
        return random.choice(types)


    def get_image(self):
       
        try:
            if self.type == 'coração':
                return pygame.image.load('coração.png').convert_alpha()
            elif self.type == 'timelapse':
                return pygame.image.load('timelapse.png').convert_alpha()
            else: # invencivel
                return pygame.image.load('invencivel.png').convert_alpha()
        except pygame.error as e:
            print(f"Erro ao carregar a imagem: {e}")
           
            fallback_image = pygame.Surface((32, 32))
            if self.type == 'coração':
                pygame.draw.circle(fallback_image, (255, 215, 0), (16, 16), 16)
            elif self.type == 'timelapse':
                pygame.draw.polygon(fallback_image, (255, 255, 0), [(16, 0), (24, 32), (0, 12), (32, 12), (8, 32)])
            else: # invencivel
                pygame.draw.polygon(fallback_image, (0, 255, 255), [(16, 0), (32, 16), (16, 32), (0, 16)])
            return fallback_image
           
    def get_score(self):
   
        if self.type == 'coração':
            return 1
        elif self.type == 'timelapse':
            return 5
        else: # invencivel
            return 10
           
    def update(self):


        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()




    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


       
        spawn_timer += 1
        if spawn_timer >= SPAWN_INTERVAL:
            x_pos = SCREEN_WIDTH + 50
            y_pos = random.randint(100, SCREEN_HEIGHT - 100)
            new_collectible = Collectible(x_pos, y_pos)
            collectibles.add(new_collectible)
            all_sprites.add(new_collectible)
            spawn_timer = 0


        player_rect = pygame.Rect(100, 300, 50, 50)
       
        collided_collectibles = pygame.sprite.spritecollide(player_rect, collectibles, True)
       
        for collectible in collided_collectibles:
            score += collectible.score
            print(f"Coletou {collectible.type}! Pontos: {collectible.score}. Pontuação total: {score}")


        all_sprites.update()

