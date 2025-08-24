import pygame
import random
import os

# --- Constants ---
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)

SAVE_FILE = "scores.txt"
SKILL_FILE = "skills.txt"

# --- Score and skill handling ---
def load_scores():
    if not os.path.exists(SAVE_FILE):
        return 0, 0
    try:
        with open(SAVE_FILE, "r") as f:
            lines = f.read().splitlines()
            high = int(lines[0]) if len(lines) > 0 and lines[0].isdigit() else 0
            last = int(lines[1]) if len(lines) > 1 and lines[1].isdigit() else 0
            return high, last
    except:
        return 0, 0

def save_scores(high, last):
    try:
        with open(SAVE_FILE, "w") as f:
            f.write(f"{high}\n{last}\n")
    except:
        pass

def load_skills():
    if not os.path.exists(SKILL_FILE):
        return []
    try:
        with open(SKILL_FILE, "r") as f:
            skills = f.read().splitlines()
            return skills
    except:
        return []

def save_skills(skills):
    try:
        with open(SKILL_FILE, "w") as f:
            for skill in skills:
                f.write(f"{skill}\n")
    except:
        pass

# --- Utility functions ---
def random_direction():
    return random.choice([(1,0), (-1,0), (0,1), (0,-1)])

def random_food_position(snake):
    while True:
        pos = [random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1)]
        if pos not in snake:
            return pos

# --- Main menu with Credits ---
def menu(screen, font, high_score, last_score, title="Ekans 🐍"):
    options = ["Start Game", "Credits", "Quit"]
    selected = 0

    while True:
        screen.fill(BLACK)
        title_font = pygame.font.SysFont("Arial", 50)
        title_text = title_font.render(title, True, GREEN)
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 50))

        for i, option in enumerate(options):
            color = YELLOW if i == selected else WHITE
            text = font.render(option, True, color)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, 200 + i*50))

        high_text = font.render(f"High Score: {high_score}", True, WHITE)
        last_text = font.render(f"Last Score: {last_score}", True, WHITE)
        screen.blit(high_text, (WIDTH//2 - high_text.get_width()//2, 350))
        screen.blit(last_text, (WIDTH//2 - last_text.get_width()//2, 380))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN:
                    choice = options[selected]
                    if choice == "Start Game":
                        return "start"
                    elif choice == "Credits":
                        credits(screen, font)
                    elif choice == "Quit":
                        return "quit"

# --- Credits page ---
def credits(screen, font):
    screen.fill(BLACK)
    title_font = pygame.font.SysFont("Arial", 50)
    text_font = pygame.font.SysFont("Arial", 30)

    title_text = title_font.render("Credits", True, CYAN)
    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 50))

    line1 = text_font.render("Created by IGoNom", True, WHITE)
    line2 = text_font.render("Assistance by ChatGPT", True, WHITE)
    line3 = text_font.render("Press any key to return", True, YELLOW)

    screen.blit(line1, (WIDTH//2 - line1.get_width()//2, 150))
    screen.blit(line2, (WIDTH//2 - line2.get_width()//2, 200))
    screen.blit(line3, (WIDTH//2 - line3.get_width()//2, 300))

    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                waiting = False

# --- Skill tree menu with stacking ---
def skill_tree_menu(screen, font, points, unlocked_skills):
    skills = ["Extra Life", "Speed Boost", "Food Magnet", "Slow Food"]
    selected = 0

    while points > 0:
        screen.fill(BLACK)
        title_font = pygame.font.SysFont("Arial", 40)
        title_text = title_font.render("Skill Tree", True, CYAN)
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 50))

        for i, skill in enumerate(skills):
            count = unlocked_skills.count(skill)
            status = f"(x{count})" if count > 0 else ""
            color = YELLOW if i == selected else WHITE
            text = font.render(f"{skill} {status}", True, color)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, 150 + i*50))

        points_text = font.render(f"Points Available: {points}", True, WHITE)
        screen.blit(points_text, (WIDTH//2 - points_text.get_width()//2, 350))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return unlocked_skills
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(skills)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(skills)
                elif event.key == pygame.K_RETURN:
                    skill = skills[selected]
                    unlocked_skills.append(skill)  # stacking skill
                    points -= 1

    return unlocked_skills

# --- Main game ---
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Ekans 🐍")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    high_score, last_score = load_scores()
    player_skills = load_skills()  # load saved skills

    while True:
        choice = menu(screen, font, high_score, last_score)
        if choice == "quit":
            pygame.quit()
            return

        # Initialize game
        score = 0
        snake = [[GRID_WIDTH // 2, GRID_HEIGHT // 2]]
        direction = [1, 0]
        food = random_food_position(snake)
        food_timer = 0
        base_food_speed = 2
        extra_lives_remaining = player_skills.count("Extra Life")

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and direction != [0, 1]:
                        direction = [0, -1]
                    elif event.key == pygame.K_DOWN and direction != [0, -1]:
                        direction = [0, 1]
                    elif event.key == pygame.K_LEFT and direction != [1, 0]:
                        direction = [-1, 0]
                    elif event.key == pygame.K_RIGHT and direction != [-1, 0]:
                        direction = [1, 0]

            # Move snake
            new_head = [snake[0][0] + direction[0], snake[0][1] + direction[1]]

            # Wall collision
            hit_wall = new_head[0] < 0 or new_head[0] >= GRID_WIDTH or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT
            if hit_wall:
                if extra_lives_remaining > 0:
                    extra_lives_remaining -= 1
                    new_head = [GRID_WIDTH // 2, GRID_HEIGHT // 2]
                    snake[0] = new_head
                else:
                    last_score = score
                    high_score = max(high_score, score)
                    save_scores(high_score, last_score)
                    screen.fill(BLACK)
                    go_font = pygame.font.SysFont("Arial", 50)
                    go_text = go_font.render("Game Over!", True, RED)
                    screen.blit(go_text, (WIDTH//2 - go_text.get_width()//2, HEIGHT//2 - 25))
                    pygame.display.flip()
                    pygame.time.wait(2000)
                    running = False
                    break

            snake.insert(0, new_head)

            # Food movement
            food_timer += 1
            slow_food_count = player_skills.count("Slow Food")
            food_speed = base_food_speed + slow_food_count  # stack slow food
            if food_timer >= food_speed:
                food_dir = random_direction()
                food[0] += food_dir[0]
                food[1] += food_dir[1]
                food[0] = max(0, min(GRID_WIDTH - 1, food[0]))
                food[1] = max(0, min(GRID_HEIGHT - 1, food[1]))
                food_timer = 0

            # Eat food
            if new_head == food:
                score += 1
                food = random_food_position(snake)
            else:
                snake.pop()

            # Draw everything
            screen.fill(BLACK)
            for i, segment in enumerate(snake):
                color = GREEN if i % 2 == 0 else DARK_GREEN
                pygame.draw.rect(screen, color, (segment[0]*CELL_SIZE, segment[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, RED, (food[0]*CELL_SIZE, food[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

            score_text = font.render(f"Score: {score}", True, WHITE)
            high_text = font.render(f"High: {high_score}", True, WHITE)
            last_text = font.render(f"Last: {last_score}", True, WHITE)
            screen.blit(score_text, (10, 10))
            screen.blit(high_text, (10, 35))
            screen.blit(last_text, (10, 60))

            pygame.display.flip()
            clock.tick(10)

        # Skill points after game over
        points_earned = score // 5
        if points_earned > 0:
            player_skills = skill_tree_menu(screen, font, points_earned, player_skills)
            save_skills(player_skills)

if __name__ == "__main__":
    main()

