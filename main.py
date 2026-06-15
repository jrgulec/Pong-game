import pygame
import sys

pygame.init()

Widht , Height = 800, 600
screen = pygame.display.set_mode((Widht , Height))
pygame.display.set_caption("Pong")

clock = pygame.time.Clock()

FPS = 60

#renkler
white = (255,255,255)
black = (0,0,0)

#raketler
player = pygame.Rect(20, Height // 2 - 50, 10, 100)
opponent = pygame.Rect(Widht - 30, Height // 2 - 50, 10, 100)

#top
ball = pygame.Rect(Widht // 2 - 10, Height // 2 - 10, 20, 20)

#Topun hizi

ball_speed_x = 5
ball_speed_y = -5

#skorlar
player_score = 0
opponent_score = 0

# Font
font = pygame.font.Font(None, 60)

while True:
    #olaylar
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    #oyuncu harketi
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player.top > 0:
        player.y -= 6
    if keys[pygame.K_s] and player.bottom < Height :
        player.y += 6

    #karsinin hareketi
    if opponent.centery < ball.centery :
        opponent.y += 4
    if opponent.centery > ball.centery :
        opponent.y -= 4

    #top hareketi
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    #topun duvara carpmasi
    if ball.top <= 0 or ball.bottom >= Height :
        ball_speed_y *= -1

    #topun rakete carpmasi
    if ball.colliderect(player) or ball.colliderect(opponent) :
        ball_speed_x *= -1

    #gol olursa
    if ball.left <= 0:
        opponent_score += 1
        ball.center = (Widht // 2, Height // 2)
        ball_speed_x *= -1

    if ball.right >= Widht :
        player_score += 1
        ball.center = (Widht // 2, Height // 2)
        ball_speed_x *= -1

    #kazanma skoru
    wining_score =5
    #ekrani temizleme
    screen.fill(black)

    #orta cizgi
    pygame.draw.line(screen, white, (Widht  // 2, 0), (Widht // 2, Height), 2)

    #raketler
    pygame.draw.rect(screen, white, player)
    pygame.draw.rect(screen, white, opponent)

    #top
    pygame.draw.rect(screen, white, ball)

    #oyun bitme kontrolu
    if player_score == wining_score or opponent_score == wining_score :
        screen.fill(black)

        if player_score == wining_score :
            win_text = font.render("Sen kazandin!", True, white)
        else:
            win_text = font.render("Oyun kazandi!", True, white)
        restart_text = font.render("R = Yeniden Oyna   Q = Cik", True, white)

        screen.blit(win_text, (Widht // 2 - win_text.get_width() // 2, Height // 2 - 60))
        screen.blit(restart_text, (Widht // 2 - restart_text.get_width() // 2, Height // 2 + 20))

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        player_score = 0
                        opponent_score = 0
                        ball.center = (Widht // 2, Height // 2)
                        ball_speed_x = 5
                        ball_speed_y = -5
                        waiting = False
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()


    #skoru ciz
    player_text = font.render(str(player_score), True, white)
    opponent_text = font.render(str(opponent_score), True, white)
    screen.blit(player_text, (Widht // 4, 20))
    screen.blit(opponent_text, (Widht * 3 // 4, 20))

    #ekrani guncelleme
    pygame.display.flip()
    clock.tick(FPS)

