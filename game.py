
import pygame
import random
import sys

# --- 初期設定 ---
pygame.init() # Pygameの初期化

# 画面サイズ (横, 縦)
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("シンプル避けゲー")

# 色の定義 (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# プレイヤーの設定
player_size = 50
player_pos = [SCREEN_WIDTH // 2, SCREEN_HEIGHT - 2 * player_size] # 初期位置

# 敵の設定
enemy_size = 50
enemy_pos = [random.randint(0, SCREEN_WIDTH - enemy_size), 0] # ランダムな位置に出現
enemy_list = [enemy_pos] # 敵のリスト
enemy_speed = 10

# 時計（フレームレート制御用）
clock = pygame.time.Clock()

# ゲームオーバーフラグ
game_over = False
score = 0
font = pygame.font.SysFont("monospace", 35)

# --- 関数の定義 ---

# 敵の落下位置を更新
def drop_enemies(enemy_list):
    if len(enemy_list) < 10 and random.randint(0, 10) < 1: # 敵を増やす確率
        x_pos = random.randint(0, SCREEN_WIDTH - enemy_size)
        y_pos = 0
        enemy_list.append([x_pos, y_pos])

# 敵を描画
def draw_enemies(enemy_list):
    for enemy_pos in enemy_list:
        pygame.draw.rect(screen, RED, (enemy_pos[0], enemy_pos[1], enemy_size, enemy_size))

# 敵の位置を更新
def update_enemy_positions(enemy_list, score):
    for idx, enemy_pos in enumerate(enemy_list):
        if enemy_pos[1] >= 0 and enemy_pos[1] < SCREEN_HEIGHT:
            enemy_pos[1] += enemy_speed
        else:
            enemy_list.pop(idx)
            score += 1 # 画面外に出たらスコア加算
    return score

# 衝突判定
def collision_check(enemy_list, player_pos):
    for enemy_pos in enemy_list:
        if detect_collision(player_pos, enemy_pos):
            return True
    return False

def detect_collision(player_pos, enemy_pos):
    p_x = player_pos[0]
    p_y = player_pos[1]
    e_x = enemy_pos[0]
    e_y = enemy_pos[1]

    if (e_x >= p_x and e_x < (p_x + player_size)) or (p_x >= e_x and p_x < (e_x + enemy_size)):
        if (e_y >= p_y and e_y < (p_y + player_size)) or (p_y >= e_y and p_y < (e_y + enemy_size)):
            return True
    return False

# --- メインループ ---
while not game_over:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    # キー操作
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_pos[0] > 0:
        player_pos[0] -= 10
    if keys[pygame.K_RIGHT] and player_pos[0] < SCREEN_WIDTH - player_size:
        player_pos[0] += 10

    # 画面の更新
    screen.fill(BLACK) # 背景を黒で塗りつぶす

    # 敵の処理
    drop_enemies(enemy_list)
    score = update_enemy_positions(enemy_list, score)
    draw_enemies(enemy_list)

    if collision_check(enemy_list, player_pos):
        game_over = True
        break

    # プレイヤーの描画 (青い四角)
    pygame.draw.rect(screen, BLUE, (player_pos[0], player_pos[1], player_size, player_size))

    # スコア表示
    text = "Score:" + str(score)
    label = font.render(text, 1, WHITE)
    screen.blit(label, (SCREEN_WIDTH - 200, SCREEN_HEIGHT - 40))

    clock.tick(30) # 1秒間に30フレーム
    pygame.display.update() # 画面全体を更新

# ゲームオーバー時の表示
print(f"Game Over! 最終スコア: {score}")