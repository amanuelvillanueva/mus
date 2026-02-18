"""
UI system for LIMUS using Pygame
"""

import pygame
from config import Config

class GameUI:
    """Handles all UI rendering and input"""
    
    def __init__(self, config: Config):
        """Initialize UI"""
        self.config = config
        
        # Initialize pygame before using any pygame functionality
        pygame.init()
        
        self.screen = pygame.display.set_mode(
            (config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
        )
        pygame.display.set_caption("LIMUS v0.51 - Juego de Mus para Linux")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def draw_menu(self):
        """Draw main menu"""
        self.screen.fill(self.config.WHITE)
        
        title = self.font.render("LIMUS - Juego de Mus", True, self.config.BLACK)
        self.screen.blit(title, (150, 50))
        
        option1 = self.small_font.render("1. Play Game", True, self.config.BLACK)
        option2 = self.small_font.render("2. Tournament", True, self.config.BLACK)
        option3 = self.small_font.render("3. Exit", True, self.config.BLACK)
        
        self.screen.blit(option1, (200, 150))
        self.screen.blit(option2, (200, 200))
        self.screen.blit(option3, (200, 250))
        
        pygame.display.flip()
    
    def draw_config(self):
        """Draw configuration screen"""
        self.screen.fill(self.config.WHITE)
        
        title = self.font.render("Configuration", True, self.config.BLACK)
        self.screen.blit(title, (200, 50))
        
        pygame.display.flip()
    
    def draw_results(self, players):
        """Draw game results"""
        self.screen.fill(self.config.WHITE)
        
        title = self.font.render("Results", True, self.config.BLACK)
        self.screen.blit(title, (300, 50))
        
        y = 150
        for player in players:
            result = self.small_font.render(
                f"{player.name}: {player.points} pts",
                True,
                self.config.BLACK
            )
            self.screen.blit(result, (100, y))
            y += 40
        
        pygame.display.flip()
    
    def show_message(self, message: str):
        """Show a message on screen"""
        self.screen.fill(self.config.WHITE)
        msg = self.small_font.render(message, True, self.config.BLACK)
        self.screen.blit(msg, (50, 250))
        pygame.display.flip()
        pygame.time.wait(2000)
    
    def get_input(self) -> int:
        """Get numeric input from user"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return -1
            if event.type == pygame.KEYDOWN:
                if event.unicode.isdigit():
                    return int(event.unicode)
        return 0
    
    def get_yes_no_input(self, question: str) -> bool:
        """Get yes/no input from user"""
        self.show_message(f"{question} (Y/N)")
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_y:
                        return True
                    if event.key == pygame.K_n:
                        return False
    
    def update(self):
        """Update display"""
        self.clock.tick(self.config.FPS)