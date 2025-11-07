import pygame, random, math

# Inicialização do pygame
pygame.init()

# Configurações da tela
LARGURA, ALTURA = 400, 400
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Caça ao Alvo Colorido")

# Relógio para FPS
relogio = pygame.time.Clock()

# Definição de cores
VERDE = (0, 255, 100)
VERMELHO = (255, 60, 60)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

# Jogador e alvo
player = pygame.Rect(200, 200, 30, 30)
alvo = pygame.Rect(random.randint(0, 370), random.randint(0, 370), 25, 25)

# Pontuação
score = 0
velocidade = 5
efeitos = []  # lista para partículas/efeitos

# Fonte
fonte = pygame.font.SysFont("consolas", 28, bold=True)

# Função para gradiente animado
def fundo_animado(t):
    r = int(50 + 50 * math.sin(t / 40))
    g = int(50 + 50 * math.sin(t / 60 + 2))
    b = int(100 + 80 * math.sin(t / 80 + 4))
    tela.fill((r, g, b))

# Função para desenhar pontuação
def desenhar_pontuacao():
    texto = fonte.render(f"Pontos: {score}", True, BRANCO)
    tela.blit(texto, (10, 10))

# Função para limitar o movimento do jogador
def limitar_movimento():
    player.x = max(0, min(player.x, LARGURA - player.width))
    player.y = max(0, min(player.y, ALTURA - player.height))

# Função para criar efeito de explosão colorida
def explosao(x, y):
    for _ in range(15):
        efeitos.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-3, 3),
            "vy": random.uniform(-3, 3),
            "cor": random.choice([(255, 255, 0), (255, 0, 0), (0, 255, 255), (255, 0, 255)]),
            "vida": random.randint(15, 30)
        })

# Loop principal
tempo = 0
while True:
    tempo += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Movimento do jogador
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        player.x -= velocidade
    if teclas[pygame.K_RIGHT]:
        player.x += velocidade
    if teclas[pygame.K_UP]:
        player.y -= velocidade
    if teclas[pygame.K_DOWN]:
        player.y += velocidade

    limitar_movimento()

    # Colisão com o alvo
    if player.colliderect(alvo):
        score += 1
        alvo.x = random.randint(0, LARGURA - alvo.width)
        alvo.y = random.randint(0, ALTURA - alvo.height)
        explosao(player.centerx, player.centery)
        velocidade = 5 + score // 5  # aumenta velocidade gradualmente

    # Fundo animado
    fundo_animado(tempo)

    # Atualiza e desenha efeitos (partículas)
    for part in efeitos[:]:
        part["x"] += part["vx"]
        part["y"] += part["vy"]
        part["vida"] -= 1
        pygame.draw.circle(tela, part["cor"], (int(part["x"]), int(part["y"])), 3)
        if part["vida"] <= 0:
            efeitos.remove(part)

    # Desenha jogador e alvo
    pygame.draw.rect(tela, VERDE, player, border_radius=6)
    pygame.draw.rect(tela, VERMELHO, alvo, border_radius=6)

    # Desenha pontuação
    desenhar_pontuacao()

    # Atualiza a tela
    pygame.display.update()
    relogio.tick(60)
