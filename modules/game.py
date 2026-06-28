# # game.py
# import pygame
# from modules.head_control import HeadController

# class FlappyBirdGame:
#     def __init__(self):
#         pygame.init()
#         self.screen = pygame.display.set_mode((800, 512))  # Screen size
#         self.clock = pygame.time.Clock()

#         # Load game assets
#         self.bird = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bird.png').convert_alpha()
#         self.background = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bandg.png').convert_alpha()
#         self.pipe = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipes.png').convert_alpha()

#         self.bird_y = 250  # Initial bird position
#         self.bird_movement = 0

#         self.head_controller = HeadController()

#     def run_game(self):
#         running = True
#         while running:
#             self.screen.blit(self.background, (0, 0))

#             # Handle Events
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     running = False

#             # Get head movement
#             movement_direction = self.head_controller.get_head_movement()

#             # Control the bird based on head movement
#             if movement_direction == 'up':
#                 self.bird_movement = -5  # Move bird up
#             elif movement_direction == 'down':
#                 self.bird_movement = 5  # Move bird down
#             else:
#                 self.bird_movement = 1  # Natural falling movement

#             # Update bird position
#             self.bird_y += self.bird_movement

#             # Boundary control
#             if self.bird_y < 0:
#                 self.bird_y = 0
#             if self.bird_y > 512 - self.bird.get_height():
#                 self.bird_y = 512 - self.bird.get_height()

#             # Draw the bird
#             self.screen.blit(self.bird, (50, self.bird_y))

#             # Update display
#             pygame.display.update()
#             self.clock.tick(30)  # 30 FPS

#         self.head_controller.release()
#         pygame.quit()

# # For testing purposes
# if __name__ == "__main__":
#     game = FlappyBirdGame()
#     game.run_game()

  
# import pygame
# import random
# from modules.head_control import HeadController

# class FlappyBirdGame:
#     def __init__(self):
#         pygame.init()
#         self.screen = pygame.display.set_mode((900, 512))
#         self.clock = pygame.time.Clock()

#         # Load game assets
#         self.bird = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bird.png').convert_alpha()
#         self.background = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bandg.png').convert_alpha()
#         self.pipe_top = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe1.png').convert_alpha()
#         self.pipe_bottom = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe2.png').convert_alpha()

#         # Initial bird position
#         self.bird_y = 250
#         self.bird_movement = 0

#         # Pipe settings
#         self.pipe_gap = 170  # Gap between top and bottom pipes
#         self.pipe_velocity = 3 # Speed at which pipes move
#         self.pipe_list = []  # To store pipe positions
#         self.spawn_pipe()  # Spawn initial pipes

#         self.head_controller = HeadController()
#         self.score = 0
#         self.font = pygame.font.SysFont('Arial', 30)

#         self.game_over = False

#     def spawn_pipe(self):
#         # Randomize pipe height for variation
#         pipe_height = random.randint(150, 300)
#         pipe_top_y = pipe_height - self.pipe_top.get_height()
#         pipe_bottom_y = pipe_height + self.pipe_gap
#         pipe_x = 300  # Start pipe off-screen

#         self.pipe_list.append([pipe_x, pipe_top_y, pipe_bottom_y])

#     def move_pipes(self):
#         for pipe in self.pipe_list:
#             pipe[0] -= self.pipe_velocity

#         # Remove pipes that go off-screen and spawn new pipes
#         if self.pipe_list[0][0] < -self.pipe_top.get_width():
#             self.pipe_list.pop(0)
#             self.spawn_pipe()

#     def check_collision(self):
#         bird_rect = pygame.Rect(50, self.bird_y, self.bird.get_width(), self.bird.get_height())

#         for pipe in self.pipe_list:
#             pipe_top_rect = pygame.Rect(pipe[0], pipe[1], self.pipe_top.get_width(), self.pipe_top.get_height())
#             pipe_bottom_rect = pygame.Rect(pipe[0], pipe[2], self.pipe_bottom.get_width(), self.pipe_bottom.get_height())

#             if bird_rect.colliderect(pipe_top_rect) or bird_rect.colliderect(pipe_bottom_rect):
#                 return True

#         if self.bird_y <= 0 or self.bird_y >= 512 - self.bird.get_height():
#             return True

#         return False

#     def update_score(self):
#         for pipe in self.pipe_list:
#             if pipe[0] == 50:  # When bird passes the pipe
#                 self.score += 1

#     def display_game_over(self):
#         text = self.font.render("Game Over", True, (255, 0, 0))
#         self.screen.blit(text, (100, 256))

#     def display_score(self):
#         score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
#         self.screen.blit(score_text, (10, 10))

#     def run_game(self):
#         while True:
#             self.screen.blit(self.background, (0, 0))

#             # Handle events
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     return

#             if not self.game_over:
#                 # Get head movement
#                 movement_direction = self.head_controller.get_head_movement()

#                 # Control the bird based on head movement
#                 if movement_direction == 'up':
#                     self.bird_movement = -5  # Move bird up
#                 elif movement_direction == 'down':
#                     self.bird_movement = 5  # Move bird down
#                 else:
#                     self.bird_movement = 1  # Natural falling movement

#                 # Update bird position
#                 self.bird_y += self.bird_movement

#                 # Move pipes
#                 self.move_pipes()

#                 # Check for collisions
#                 if self.check_collision():
#                     self.game_over = True

#                 # Update score
#                 self.update_score()

#             # Draw bird and pipes
#             self.screen.blit(self.bird, (50, self.bird_y))
#             for pipe in self.pipe_list:
#                 self.screen.blit(self.pipe_top, (pipe[0], pipe[1]))
#                 self.screen.blit(self.pipe_bottom, (pipe[0], pipe[2]))

#             # Display score
#             self.display_score()

#             # If game over, display game over message
#             if self.game_over:
#                 self.display_game_over()

#             # Update display
#             pygame.display.update()
#             self.clock.tick(30)

#         self.head_controller.release()

# # For testing purposes
# if __name__ == "__main__":
#     game = FlappyBirdGame()
#     game.run_game()



# import pygame
# import random
# from modules.head_control import HeadController

# class FlappyBirdGame:
#     def __init__(self):
#         pygame.init()
#         self.screen = pygame.display.set_mode((800, 512))
#         self.clock = pygame.time.Clock()

#         # Load game assets
#         self.bird = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bird.png').convert_alpha()
#         self.background = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\background.png').convert_alpha()
#         self.pipe_top = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe1.png').convert_alpha()
#         self.pipe_bottom = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe2.png').convert_alpha()

#         # Initial bird position
#         self.bird_y = 250
#         self.bird_movement = 0

#         # Pipe settings
#         self.pipe_gap = 170  # Gap between top and bottom pipes
#         self.pipe_velocity = 6 # Speed at which pipes move
#         self.pipe_list = []  # To store pipe positions
#         self.spawn_pipe()  # Spawn initial pipes

#         # Head control input
#         self.head_controller = HeadController()
#         self.score = 0
#         self.font = pygame.font.SysFont('Arial', 30)

#         self.game_over = False
#         self.is_paused = False  # Track if game is paused

#         # Button placeholders
#         self.restart_button = pygame.Surface((150, 50))
#         self.restart_button.fill((255, 0, 0))  # Red button for restart
#         self.pause_button = pygame.Surface((150, 50))
#         self.pause_button.fill((0, 255, 0))  # Green button for pause
#         self.quit_button = pygame.Surface((150, 50))
#         self.quit_button.fill((0, 0, 255))  # Blue button for quit

#     def spawn_pipe(self):
#         pipe_height = random.randint(150, 300)
#         pipe_top_y = pipe_height - self.pipe_top.get_height()
#         pipe_bottom_y = pipe_height + self.pipe_gap
#         pipe_x = 800  # Start pipe just off the screen

#         self.pipe_list.append([pipe_x, pipe_top_y, pipe_bottom_y])

#     def move_pipes(self):
#         for pipe in self.pipe_list:
#             pipe[0] -= self.pipe_velocity

#         # Remove pipes that go off-screen and spawn new ones
#         if self.pipe_list[0][0] < -self.pipe_top.get_width():
#             self.pipe_list.pop(0)
#             self.spawn_pipe()

#     def check_collision(self):
#         bird_rect = pygame.Rect(50, self.bird_y, self.bird.get_width(), self.bird.get_height())

#         for pipe in self.pipe_list:
#             pipe_top_rect = pygame.Rect(pipe[0], pipe[1], self.pipe_top.get_width(), self.pipe_top.get_height())
#             pipe_bottom_rect = pygame.Rect(pipe[0], pipe[2], self.pipe_bottom.get_width(), self.pipe_bottom.get_height())

#             if bird_rect.colliderect(pipe_top_rect) or bird_rect.colliderect(pipe_bottom_rect):
#                 return True

#         if self.bird_y <= 0 or self.bird_y >= 512 - self.bird.get_height():
#             return True

#         return False

#     def update_score(self):
#         for pipe in self.pipe_list:
#             if pipe[0] == 50:  # When bird passes a pipe
#                 self.score += 1
#                 # Increase pipe speed every 5 points for more challenge
#                 if self.score % 5 == 0:
#                     self.pipe_velocity += 0.5

#     def draw_buttons(self):
#         # Draw buttons on the screen
#         self.screen.blit(self.restart_button, (100, 450))
#         self.screen.blit(self.pause_button, (300, 450))
#         self.screen.blit(self.quit_button, (500, 450))

#     def handle_button_clicks(self, event):
#         mouse_x, mouse_y = pygame.mouse.get_pos()

#         # Define button rectangles for collision detection
#         restart_button_rect = pygame.Rect(100, 450, 150, 50)
#         pause_button_rect = pygame.Rect(300, 450, 150, 50)
#         quit_button_rect = pygame.Rect(500, 450, 150, 50)

#         if event.type == pygame.MOUSEBUTTONDOWN:
#             if restart_button_rect.collidepoint((mouse_x, mouse_y)):
#                 self.restart_game()
#             elif pause_button_rect.collidepoint((mouse_x, mouse_y)):
#                 self.is_paused = not self.is_paused  # Toggle pause state
#             elif quit_button_rect.collidepoint((mouse_x, mouse_y)):
#                 pygame.quit()
#                 exit()

#     def restart_game(self):
#         # Reset all variables for a fresh start
#         self.bird_y = 250
#         self.bird_movement = 0
#         self.pipe_list = []
#         self.spawn_pipe()
#         self.score = 0
#         self.game_over = False
#         self.is_paused = False

#     def display_game_over(self):
#         game_over_text = self.font.render("Game Over", True, (255, 0, 0))
#         restart_text = self.font.render("Press Restart to Play Again", True, (255, 255, 255))
#         self.screen.blit(game_over_text, (300, 200))
#         self.screen.blit(restart_text, (200, 250))

#     def display_score(self):
#         score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
#         self.screen.blit(score_text, (350, 10))

#     def run_game(self):
#         while True:
#             self.screen.blit(self.background, (0, 0))

#             # Handle events
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     return
#                 self.handle_button_clicks(event)

#             if not self.game_over and not self.is_paused:
#                 movement_direction = self.head_controller.get_head_movement()

#                 # Control the bird based on head movement
#                 if movement_direction == 'up':
#                     self.bird_movement = -5
#                 elif movement_direction == 'down':
#                     self.bird_movement = 5
#                 else:
#                     self.bird_movement = 1  # Natural falling movement

#                 # Update bird position
#                 self.bird_y += self.bird_movement

#                 # Move pipes
#                 self.move_pipes()

#                 # Check for collisions
#                 if self.check_collision():
#                     self.game_over = True

#                 # Update score
#                 self.update_score()

#             # Draw bird, pipes, score, buttons
#             self.screen.blit(self.bird, (50, self.bird_y))
#             for pipe in self.pipe_list:
#                 self.screen.blit(self.pipe_top, (pipe[0], pipe[1]))
#                 self.screen.blit(self.pipe_bottom, (pipe[0], pipe[2]))

#             self.display_score()
#             self.draw_buttons()

#             if self.game_over:
#                 self.display_game_over()

#             pygame.display.update()
#             self.clock.tick(30)

#         self.head_controller.release()


# # For testing purposes
# if __name__ == "__main__":
#     game = FlappyBirdGame()
#     game.run_game()

# import pygame
# import random
# from modules.head_control import HeadController

# class FlappyBirdGame:
#     def __init__(self):
#         pygame.init()
#         self.screen = pygame.display.set_mode((800, 512))
#         self.clock = pygame.time.Clock()

#         # Load game assets
#         self.bird = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bird.png').convert_alpha()
#         self.background = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\background.png').convert_alpha()
#         self.pipe_top = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe1.png').convert_alpha()
#         self.pipe_bottom = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe2.png').convert_alpha()

#         # Initial bird position
#         self.bird_y = 250
#         self.bird_movement = 0

#         # Pipe settings
#         self.pipe_gap = 170  # Gap between top and bottom pipes
#         self.pipe_velocity = 3  # Initial speed at which pipes move
#         self.pipe_list = []  # To store pipe positions
#         self.spawn_pipe()  # Spawn initial pipes

#         # Head control input
#         self.head_controller = HeadController()
#         self.score = 0
#         self.font = pygame.font.SysFont('Arial', 30)

#         self.game_over = False
#         self.is_paused = False  # Track if game is paused
#         self.game_started = False  # Flag to check if game has started

#         # Button placeholders
#         self.restart_button = pygame.Surface((150, 50))
#         self.restart_button.fill((255, 0, 0))  # Red button for restart
#         self.pause_button = pygame.Surface((150, 50))
#         self.pause_button.fill((0, 255, 0))  # Green button for pause
#         self.quit_button = pygame.Surface((150, 50))
#         self.quit_button.fill((0, 0, 255))  # Blue button for quit

#         # Start button
#         self.start_button = pygame.Surface((200, 60))
#         self.start_button.fill((0, 255, 255))  # Cyan button for start

#         # Font for button text
#         self.button_font = pygame.font.SysFont('Arial', 25)

#     def spawn_pipe(self):
#         pipe_height = random.randint(150, 300)
#         pipe_top_y = pipe_height - self.pipe_top.get_height()
#         pipe_bottom_y = pipe_height + self.pipe_gap
#         pipe_x = 800  # Start pipe just off the screen

#         self.pipe_list.append([pipe_x, pipe_top_y, pipe_bottom_y])

#     def move_pipes(self):
#         for pipe in self.pipe_list:
#             pipe[0] -= self.pipe_velocity

#         # Remove pipes that go off-screen and spawn new ones
#         if self.pipe_list[0][0] < -self.pipe_top.get_width():
#             self.pipe_list.pop(0)
#             self.spawn_pipe()

#     def check_collision(self):
#         bird_rect = pygame.Rect(50, self.bird_y, self.bird.get_width(), self.bird.get_height())

#         for pipe in self.pipe_list:
#             pipe_top_rect = pygame.Rect(pipe[0], pipe[1], self.pipe_top.get_width(), self.pipe_top.get_height())
#             pipe_bottom_rect = pygame.Rect(pipe[0], pipe[2], self.pipe_bottom.get_width(), self.pipe_bottom.get_height())

#             if bird_rect.colliderect(pipe_top_rect) or bird_rect.colliderect(pipe_bottom_rect):
#                 return True

#         if self.bird_y <= 0 or self.bird_y >= 512 - self.bird.get_height():
#             return True

#         return False

#     def update_score(self):
#         for pipe in self.pipe_list:
#             if pipe[0] == 50:  # When bird passes a pipe
#                 self.score += 1
#                 # Increase pipe speed every 5 points for more challenge
#                 if self.score % 5 == 0:
#                     self.pipe_velocity += 0.5

#     def draw_buttons(self):
#         # Draw buttons on the screen
#         self.screen.blit(self.restart_button, (100, 450))
#         self.screen.blit(self.pause_button, (300, 450))
#         self.screen.blit(self.quit_button, (500, 450))

#         # Draw button text labels
#         restart_text = self.button_font.render("Restart", True, (255, 255, 255))
#         pause_text = self.button_font.render("Pause", True, (255, 255, 255))
#         quit_text = self.button_font.render("Quit", True, (255, 255, 255))

#         self.screen.blit(restart_text, (125, 460))  # Positioning text in the middle of the button
#         self.screen.blit(pause_text, (335, 460))
#         self.screen.blit(quit_text, (540, 460))

#     def handle_button_clicks(self, event):
#         mouse_x, mouse_y = pygame.mouse.get_pos()

#         # Define button rectangles for collision detection
#         restart_button_rect = pygame.Rect(100, 450, 150, 50)
#         pause_button_rect = pygame.Rect(300, 450, 150, 50)
#         quit_button_rect = pygame.Rect(500, 450, 150, 50)

#         if event.type == pygame.MOUSEBUTTONDOWN:
#             if restart_button_rect.collidepoint((mouse_x, mouse_y)):
#                 self.restart_game()
#             elif pause_button_rect.collidepoint((mouse_x, mouse_y)):
#                 self.is_paused = not self.is_paused  # Toggle pause state
#             elif quit_button_rect.collidepoint((mouse_x, mouse_y)):
#                 pygame.quit()
#                 exit()

#     def restart_game(self):
#         # Reset all variables for a fresh start
#         self.bird_y = 250
#         self.bird_movement = 0
#         self.pipe_list = []
#         self.spawn_pipe()
#         self.score = 0
#         self.game_over = False
#         self.is_paused = False

#     def display_game_over(self):
#         game_over_text = self.font.render("Game Over", True, (255, 0, 0))
#         restart_text = self.font.render("Press Restart to Play Again", True, (255, 255, 255))
#         self.screen.blit(game_over_text, (300, 200))
#         self.screen.blit(restart_text, (200, 250))

#     def display_score(self):
#         score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
#         self.screen.blit(score_text, (350, 10))

#     def start_screen(self):
#         while not self.game_started:
#             self.screen.fill((0, 0, 0))  # Black background
#             self.screen.blit(self.start_button, (300, 200))

#             start_text = self.button_font.render("Start Game", True, (0, 0, 0))
#             self.screen.blit(start_text, (330, 215))  # Position text in the center of the button

#             pygame.display.update()

#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     exit()
#                 elif event.type == pygame.MOUSEBUTTONDOWN:
#                     mouse_x, mouse_y = pygame.mouse.get_pos()
#                     start_button_rect = pygame.Rect(300, 200, 200, 60)
#                     if start_button_rect.collidepoint((mouse_x, mouse_y)):
#                         self.game_started = True  # Start the game

#     def run_game(self):
#         # Display start screen
#         self.start_screen()

#         while True:
#             self.screen.blit(self.background, (0, 0))

#             # Handle events
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     return
#                 self.handle_button_clicks(event)

#             if not self.game_over and not self.is_paused:
#                 movement_direction = self.head_controller.get_head_movement()

#                 # Control the bird based on head movement
#                 if movement_direction == 'up':
#                     self.bird_movement = -5
#                 elif movement_direction == 'down':
#                     self.bird_movement = 5
#                 else:
#                     self.bird_movement = 1  # Natural falling movement

#                 # Update bird position
#                 self.bird_y += self.bird_movement

#                 # Move pipes
#                 self.move_pipes()

#                 # Check for collisions
#                 if self.check_collision():
#                     self.game_over = True

#                 # Update score
#                 self.update_score()

#             # Draw bird, pipes, score, buttons
#             self.screen.blit(self.bird, (50, self.bird_y))
#             for pipe in self.pipe_list:
#                 self.screen.blit(self.pipe_top, (pipe[0], pipe[1]))
#                 self.screen.blit(self.pipe_bottom, (pipe[0], pipe[2]))

#             self.display_score()
#             self.draw_buttons()

#             if self.game_over:
#                 self.display_game_over()

#             pygame.display.update()
#             self.clock.tick(30)

#         self.head_controller.release()

# # For testing purposes
# if __name__ == "__main__":
#     game = FlappyBirdGame()
#     game.run_game()


import pygame
import random
from modules.head_control import HeadController

class FlappyBirdGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 512))
        self.clock = pygame.time.Clock()

        # Load game assets
        self.bird = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\bird.png').convert_alpha()
        self.background = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\background.png').convert_alpha()
        self.pipe_top = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe1.png').convert_alpha()
        self.pipe_bottom = pygame.image.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\pipe2.png').convert_alpha()

        # Load background music
        pygame.mixer.music.load('D:\\b.Tech\\Mrunali\\handicap game\\assets\\1-track-1.mp3')
        pygame.mixer.music.play(-1) 

        # Initial bird position
        self.bird_y = 250
        self.bird_movement = 0

        # Pipe settings
        self.pipe_gap = 170  # Gap between top and bottom pipes
        self.pipe_velocity = 3  # Initial speed at which pipes move
        self.pipe_list = []  # To store pipe positions
        self.spawn_pipe()  # Spawn initial pipes

        # Head control input
        self.head_controller = HeadController()
        self.score = 0
        self.font = pygame.font.SysFont('Arial', 30)

        self.game_over = False
        self.is_paused = False  # Track if game is paused
        self.game_started = False  # Flag to check if game has started

        # Button placeholders
        self.restart_button = pygame.Surface((150, 50))
        self.restart_button.fill((255, 0, 0))  # Red button for restart
        self.pause_button = pygame.Surface((150, 50))
        self.pause_button.fill((0, 255, 0))  # Green button for pause
        self.quit_button = pygame.Surface((150, 50))
        self.quit_button.fill((0, 0, 255))  # Blue button for quit

        # Start button
        self.start_button = pygame.Surface((200, 60))
        self.start_button.fill((0, 255, 255))  # Cyan button for start

        # Font for button text
        self.button_font = pygame.font.SysFont('Arial', 25)

    def spawn_pipe(self):
        pipe_height = random.randint(150, 300)
        pipe_top_y = pipe_height - self.pipe_top.get_height()
        pipe_bottom_y = pipe_height + self.pipe_gap
        pipe_x = 800  # Start pipe just off the screen

        self.pipe_list.append([pipe_x, pipe_top_y, pipe_bottom_y])

    def move_pipes(self):
        for pipe in self.pipe_list:
            pipe[0] -= self.pipe_velocity

        # Remove pipes that go off-screen and spawn new ones
        if self.pipe_list[0][0] < -self.pipe_top.get_width():
            self.pipe_list.pop(0)
            self.spawn_pipe()

    def check_collision(self):
        bird_rect = pygame.Rect(50, self.bird_y, self.bird.get_width(), self.bird.get_height())

        for pipe in self.pipe_list:
            pipe_top_rect = pygame.Rect(pipe[0], pipe[1], self.pipe_top.get_width(), self.pipe_top.get_height())
            pipe_bottom_rect = pygame.Rect(pipe[0], pipe[2], self.pipe_bottom.get_width(), self.pipe_bottom.get_height())

            if bird_rect.colliderect(pipe_top_rect) or bird_rect.colliderect(pipe_bottom_rect):
                return True

        if self.bird_y <= 0 or self.bird_y >= 512 - self.bird.get_height():
            return True

        return False

    def update_score(self):
        for pipe in self.pipe_list:
            if pipe[0] == 50:  # When bird passes a pipe
                self.score += 1
                # Increase pipe speed every 5 points for more challenge
                if self.score % 5 == 0:
                    self.pipe_velocity += 0.5

    def draw_buttons(self):
        # Draw buttons on the screen
        self.screen.blit(self.restart_button, (100, 450))
        self.screen.blit(self.pause_button, (300, 450))
        self.screen.blit(self.quit_button, (500, 450))

        # Draw button text labels
        restart_text = self.button_font.render("Restart", True, (255, 255, 255))
        pause_text = self.button_font.render("Pause", True, (255, 255, 255))
        quit_text = self.button_font.render("Quit", True, (255, 255, 255))

        self.screen.blit(restart_text, (125, 460))  # Positioning text in the middle of the button
        self.screen.blit(pause_text, (335, 460))
        self.screen.blit(quit_text, (540, 460))

    def handle_button_clicks(self, event):
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Define button rectangles for collision detection
        restart_button_rect = pygame.Rect(100, 450, 150, 50)
        pause_button_rect = pygame.Rect(300, 450, 150, 50)
        quit_button_rect = pygame.Rect(500, 450, 150, 50)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if restart_button_rect.collidepoint((mouse_x, mouse_y)):
                self.restart_game()
            elif pause_button_rect.collidepoint((mouse_x, mouse_y)):
                self.is_paused = not self.is_paused  # Toggle pause state
            elif quit_button_rect.collidepoint((mouse_x, mouse_y)):
                pygame.quit()
                exit()

    def restart_game(self):
        # Reset all variables for a fresh start
        self.bird_y = 250
        self.bird_movement = 0
        self.pipe_list = []
        self.spawn_pipe()
        self.score = 0
        self.game_over = False
        self.is_paused = False
        pygame.mixer.music.play(-1)  # Restart the background music

    def display_game_over(self):
        game_over_text = self.font.render("Game Over", True, (255, 0, 0))
        restart_text = self.font.render("Press Restart to Play Again", True, (255, 255, 255))
        self.screen.blit(game_over_text, (300, 200))
        self.screen.blit(restart_text, (200, 250))
        pygame.mixer.music.stop()  # Stop the music when the game is over

    def display_score(self):
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (350, 10))

    def start_screen(self):
        pygame.mixer.music.play(-1)  # Play background music in a loop
        while not self.game_started:
            self.screen.fill((0, 0, 0))  # Black background
            self.screen.blit(self.start_button, (300, 200))

            start_text = self.button_font.render("Start Game", True, (0, 0, 0))
            self.screen.blit(start_text, (330, 215))  # Position text in the center of the button

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    start_button_rect = pygame.Rect(300, 200, 200, 60)
                    if start_button_rect.collidepoint((mouse_x, mouse_y)):
                        self.game_started = True  # Start the game

    def run_game(self):
        # Display start screen
        self.start_screen()

        while True:
            self.screen.blit(self.background, (0, 0))

            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                self.handle_button_clicks(event)

            if not self.game_over and not self.is_paused:
                movement_direction = self.head_controller.get_head_movement()

                # Control the bird based on head movement
                if movement_direction == 'up':
                    self.bird_movement = -5
                elif movement_direction == 'down':
                    self.bird_movement = 5
                else:
                    self.bird_movement = 1  # Natural falling movement

                # Update bird position
                self.bird_y += self.bird_movement

                # Move pipes
                self.move_pipes()

                # Check for collisions
                if self.check_collision():
                    self.game_over = True

                # Update score
                self.update_score()

            # Draw bird, pipes, score, buttons
            self.screen.blit(self.bird, (50, self.bird_y))
            for pipe in self.pipe_list:
                self.screen.blit(self.pipe_top, (pipe[0], pipe[1]))
                self.screen.blit(self.pipe_bottom, (pipe[0], pipe[2]))

            self.display_score()
            self.draw_buttons()

            if self.game_over:
                self.display_game_over()

            pygame.display.update()
            self.clock.tick(30)

        self.head_controller.release()


# For testing purposes
if __name__ == "__main__":
    game = FlappyBirdGame()
    game.run_game()

