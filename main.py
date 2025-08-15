import pygame
print(pygame.version)
import random

# iniciando o pygame

pygame.init()
#TELA DO JOGO
ALTURA_TELA = 720
LARGURA_TELA = 1280 
screen = pygame.display.set_mode((LARGURA_TELA,ALTURA_TELA)) # dentro do set_mode deve-se colocar largura e altura!

running = True
pygame.display.set_caption("Jogo da cobrinha")

CELULA = 20

#FPS
clock = pygame.time.Clock()
#CORES
FUNDO = (145,177,228)
COR_COBRA = (93,51,108)
GAMEOVER = (197,44,41)
COR_COMIDA = (217, 59, 28)


#TEXTO GAMEOVER
fonte = pygame.font.SysFont("airal", 48)


#ESTADO DO JOGO
game_over = False

#CONFIG_MOVIMENTOS_COBRA 
direcao = "direita"
INTERVALO_MOVIMENTO = 100
ultimo_movimento = 0

#GERANDO POSIÇÃO ALEATÓRIA
def gerar_pos_aleatoria():
    x = random.randrange(0,LARGURA_TELA - CELULA,CELULA)
    y = random.randrange(0,ALTURA_TELA - CELULA,CELULA)
    return x,y

#DEFINIR O RECT DA COBRA (x,y, largura, altura) 
cobra_x, cobra_y = gerar_pos_aleatoria()
comida_x,comida_y = gerar_pos_aleatoria()
corpo_cobra = [pygame.Rect(cobra_x,cobra_y,CELULA,CELULA)]
#DEFINIR RECT COMIDA 
comida = pygame.Rect(comida_x,comida_y,CELULA,CELULA)

while running:
    #eventos pygame
    for event in pygame.event.get():
        #Fechar jogo
        if event.type == pygame.QUIT: 
            running = False
        elif event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_a and direcao != 'direita':
                direcao = "esquerda"
            elif event.key == pygame.K_d and direcao !="esquerda":
                direcao = "direita"
            elif event.key == pygame.K_s and direcao != "cima":
                direcao = "baixo"
            elif event.key == pygame.K_w and direcao != "baixo":
                direcao = "cima"
            

        #MOVIMENTAÇÃO COBRA
        
    if not game_over:
        tempo_atual = pygame.time.get_ticks()
        if tempo_atual - ultimo_movimento >= INTERVALO_MOVIMENTO:
            nova_parte = corpo_cobra[0].copy()
            if direcao == "cima":
                nova_parte.y -= CELULA
            elif direcao == "baixo":
                nova_parte.y += CELULA
            elif direcao == "esquerda":
                nova_parte.x -= CELULA
            elif direcao == "direita":
                nova_parte.x += CELULA
            ultimo_movimento = tempo_atual
        
            #adiciona nova parte no inicio da lista
            corpo_cobra.insert(0,nova_parte)
            #VERIFICA A COLISÃO DA PRÓPRIA COBRA
            for parte in corpo_cobra[1:]:
                if nova_parte.colliderect(parte):
                    game_over == True
                    break
            #VEIRFICA A COLISÃO ENTRE A COBRA E A COMIDA
            if nova_parte.colliderect(comida):
    

                #REPOSICIONA A COMIDA EM UMA NOVA POSIÇÃO ALEATÓRIA
                while nova_parte.x == cobra_x or nova_parte.y == comida_y:
                    comida_x,comida_y = gerar_pos_aleatoria()
                    comida.update(comida_x,comida_y,CELULA,CELULA)
            else:
                corpo_cobra.pop()

          


    #ALTERAR O ESTADO DO JOGO
    if(corpo_cobra[0].x < 0 or corpo_cobra[0].x + corpo_cobra[0].width > LARGURA_TELA or
       corpo_cobra[0].y < 0 or corpo_cobra[0].y + corpo_cobra[0].height > ALTURA_TELA ):
        game_over = True      
    screen.fill(FUNDO)
    #EXIBIR GAMEOVER
    if game_over:
        texto_gameover = fonte.render("Game Over!", True, GAMEOVER)
        rect_gameover = texto_gameover.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2))
        screen.blit(texto_gameover, rect_gameover)
    #alterar cor de fundo da tela   
    for parte in corpo_cobra:
        pygame.draw.rect(screen, COR_COBRA, parte)
        pygame.draw.rect(screen, COR_COMIDA, comida)
    

    pygame.display.update()

    clock.tick(60)

pygame.quit()