import random
import pygame   

cell_size = 24
cols, rows = 25, 20
moves_per_second = 10

directions = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0),
}

def place_food(snake):
    occupied = set(snake)
    free_cells = [
        (x, y)
        for y in range(rows)
        for x in range(cols)
        if (x, y) not in occupied
    ]
    return random.choice(free_cells) if free_cells else None

def draw_cell(screen, position, color):
    x, y = position
    rect = (x * cell_size, y * cell_size, cell_size - 1, cell_size - 1)
    pygame.draw.rect(screen, color, rect)


def main():
    pygame.init()
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size))
    clock = pygame.time.Clock()

    snake = [(5, 4), (4, 4), (3, 4)]
    direction = (1, 0)
    food = place_food(snake)
    score = 0
    game_over = False

    while True:
        pygame.display.set_caption(f"Snake | Points: {score}")
        if game_over:
            result = "WOW!" if food is None else "Game Over"
            pygame.display.set_caption(f"{result} | Points: {score}")

        next_direction = direction

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN and event.key in directions:
                candidate = directions[event.key]
                if candidate != (-direction[0], -direction[1]):
                    next_direction = candidate

        screen.fill((24, 27, 35))
        if food is not None:
            draw_cell(screen, food, (255, 95, 95))
        for segment in snake[1:]:
            draw_cell(screen, segment, (54, 153, 94))
        draw_cell(screen, snake[0], (114, 230, 151))
        pygame.display.flip()
        clock.tick(moves_per_second)

        if game_over:
            continue

        direction = next_direction
        head_x, head_y = snake[0]
        x = head_x + direction[0]
        y = head_y + direction[1]
        new_head = (x, y)
        eating = new_head == food

        body = snake if eating else snake[:-1]
        outside = not (0 <= x < cols and 0 <= y < rows)
        if outside or new_head in body:
            game_over = True
            continue

        snake.insert(0, new_head)
        if eating:
            score += 1
            food = place_food(snake)
            game_over = food is None
        else:
            snake.pop()


if __name__ == "__main__":
    main()