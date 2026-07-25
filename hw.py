import pygame
import random
import sys
pygame.init()
WIDTH, HEIGHT = 600, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock, Paper, Scissors!")
clock = pygame.time.Clock()
WHITE = (255, 255, 255)
LIGHT_GRAY = (220, 220, 220)
DARK_GRAY = (80, 80, 80)
BLUE = (70, 130, 180)
HOVER_BLUE = (100, 149, 237)
TEXT_COLOR = (40, 40, 40)
font_title = pygame.font.SysFont("Arial", 40, bold=True)
font_text = pygame.font.SysFont("Arial", 24)
font_btn = pygame.font.SysFont("Arial", 20, bold=True)
choices = ["Rock", "Paper", "Scissors"]
player_score = 0
computer_score = 0
player_choice = ""
computer_choice = ""
game_result = "Click a button to start!"
button_width, button_height = 120, 50
buttons = {
    "Rock": pygame.Rect(70, 380, button_width, button_height),
    "Paper": pygame.Rect(240, 380, button_width, button_height),
    "Scissors": pygame.Rect(410, 380, button_width, button_height)
}
def determine_winner(player, computer):
    """Applies game logic to find the winner and returns a string message."""
    if player == computer:
        return "It's a tie!"
    if (player == "Rock" and computer == "Scissors") or \
       (player == "Paper" and computer == "Rock") or \
       (player == "Scissors" and computer == "Paper"):
        global player_score
        player_score += 1
        return "You win this round!"
    else:
        global computer_score
        computer_score += 1
        return "Computer wins this round!"
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for btn_name, btn_rect in buttons.items():
                    if btn_rect.collidepoint(mouse_pos):
                        player_choice = btn_name
                        computer_choice = random.choice(choices)
                        game_result = determine_winner(player_choice, computer_choice)
    screen.fill(WHITE)
    title_surface = font_title.render("Rock, Paper, Scissors", True, BLUE)
    screen.blit(title_surface, (WIDTH // 2 - title_surface.get_width() // 2, 30))
    pygame.draw.rect(screen, LIGHT_GRAY, (50, 100, 500, 60), border_radius=10)
    score_text = f"Player: {player_score}   |   Computer: {computer_score}"
    score_surface = font_text.render(score_text, True, TEXT_COLOR)
    screen.blit(score_surface, (WIDTH // 2 - score_surface.get_width() // 2, 115))
    if player_choice and computer_choice:
        p_selection_txt = font_text.render(f"You chose: {player_choice}", True, TEXT_COLOR)
        c_selection_txt = font_text.render(f"Computer chose: {computer_choice}", True, TEXT_COLOR)
        screen.blit(p_selection_txt, (100, 200))
        screen.blit(c_selection_txt, (340, 200))
    result_surface = font_text.render(game_result, True, DARK_GRAY)
    screen.blit(result_surface, (WIDTH // 2 - result_surface.get_width() // 2, 280))
    for btn_name, btn_rect in buttons.items():
        if btn_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, HOVER_BLUE, btn_rect, border_radius=5)
        else:
            pygame.draw.rect(screen, BLUE, btn_rect, border_radius=5)
        btn_text = font_btn.render(btn_name, True, WHITE)
        screen.blit(btn_text, (btn_rect.x + (btn_rect.width // 2 - btn_text.get_width() // 2),
                               btn_rect.y + (btn_rect.height // 2 - btn_text.get_height() // 2)))
    pygame.display.flip()
    clock.tick(60)