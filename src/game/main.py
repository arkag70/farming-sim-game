import pygame
from game.plot import Plot, PlotGrid
from game.player import Player
from game.calendar import Calendar
from game.simulation import Simulation
from game.market import Market
# from cloud.api import CloudAPI
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS

# ...existing code...

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Farming Simulation Game")
    font = pygame.font.SysFont(None, 20)
    clock = pygame.time.Clock()
    running = True

    # Initialize game components
    plots = PlotGrid()
    player = Player()
    calendar = Calendar()
    market = Market()
    simulation = Simulation(plots, player, market)

    # Prepare plot rects for click detection
    grid_rows = plots.rows
    grid_cols = plots.cols
    margin = 10
    plot_width = (SCREEN_WIDTH - 2 * margin) // grid_cols
    plot_height = (SCREEN_HEIGHT - 2 * margin) // grid_rows
    plot_color = (139, 69, 19)  # Brown

    plot_rects = []
    for row in range(grid_rows):
        row_rects = []
        for col in range(grid_cols):
            rect = pygame.Rect(
                margin + col * plot_width,
                margin + row * plot_height,
                plot_width - 2,
                plot_height - 2
            )
            row_rects.append(rect)
        plot_rects.append(row_rects)

    selected_plot = None  # Track which plot is selected

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                for row in range(grid_rows):
                    for col in range(grid_cols):
                        if plot_rects[row][col].collidepoint(mouse_pos):
                            # Deselect all plots first
                            for r in range(grid_rows):
                                for c in range(grid_cols):
                                    plots.get_plot(r, c).selected = False
                            # You can perform any action here, e.g., print or update plot
                            plots.on_click(row, col)

        # Game logic and updates
        simulation.update()
        
        # Drawing code here
        screen.fill((255, 255, 255))  # Clear screen with white

        # Draw plot grid
        for row in range(grid_rows):
            for col in range(grid_cols):
                plot = plots.get_plot(row, col)
                color = plot_color
                if plot.selected:
                    color = (205, 133, 63)  # Highlight color
                pygame.draw.rect(screen, color, plot_rects[row][col])
                label_lines = plot.get_plot_label()
                for i, line in enumerate(label_lines):
                    label_surface = font.render(line, True, (255, 255, 255))  # White text
                    label_rect = label_surface.get_rect(centerx=plot_rects[row][col].centerx)
                    label_rect.top = plot_rects[row][col].top + 5 + i * (label_surface.get_height() + 2)
                    screen.blit(label_surface, label_rect)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()