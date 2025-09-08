
import pygame
import sys
import random

# Inicializar Pygame
pygame.init()

# Configuración de la pantalla
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dispensador de Chicles")

# Colores
BACKGROUND = (50, 60, 80)
MACHINE_COLOR = (220, 60, 60)
MACHINE_ACCENT = (180, 40, 40)
WINDOW_COLOR = (170, 210, 230)
KNOB_COLOR = (250, 180, 40)
KNOB_ACCENT = (220, 140, 20)
CHUTE_COLOR = (120, 120, 130)
TEXT_COLOR = (250, 250, 250)
GUM_COLORS = [
    (255, 100, 100), (100, 255, 100), (100, 100, 255),
    (255, 255, 100), (255, 100, 255), (100, 255, 255)
]

# Clase para los chicles
class GumBall:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.radius = 15
        self.falling = False
        self.fall_speed = 0
        
    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)
        pygame.draw.circle(screen, (255, 255, 255, 128), (self.x - 5, self.y - 5), 5)
        
    def update(self):
        if self.falling:
            self.fall_speed += 0.2
            self.y += self.fall_speed
            if self.y > HEIGHT - 100:
                self.y = HEIGHT - 100
                self.falling = False

# Clase para el dispensador
class GumDispenser:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2 - 50
        self.width = 300
        self.height = 450
        self.knob_angle = 0
        self.knob_rotating = False
        self.gum_balls = []
        self.dispensed_gums = []
        self.counter = 0
        self.selected_color = random.choice(GUM_COLORS)
        
        # Crear chicles iniciales
        for i in range(8):
            self.gum_balls.append(GumBall(
                self.x - 50 + random.randint(-70, 70),
                self.y - 150 + i * 25,
                random.choice(GUM_COLORS)
            ))
    
    def draw(self):
        # Dibujar la máquina
        pygame.draw.rect(screen, MACHINE_COLOR, 
                         (self.x - self.width//2, self.y - self.height//2, 
                          self.width, self.height), border_radius=20)
        pygame.draw.rect(screen, MACHINE_ACCENT, 
                         (self.x - self.width//2, self.y - self.height//2, 
                          self.width, self.height), width=10, border_radius=20)
        
        # Dibujar la ventana
        pygame.draw.rect(screen, WINDOW_COLOR, 
                         (self.x - 100, self.y - self.height//2 + 50, 
                          200, 300), border_radius=10)
        pygame.draw.rect(screen, (50, 80, 100), 
                         (self.x - 100, self.y - self.height//2 + 50, 
                          200, 300), width=5, border_radius=10)
        
        # Dibujar los chicles dentro de la máquina
        for gum in self.gum_balls:
            gum.draw()
        
        # Dibujar la perilla
        knob_x = self.x + 100
        knob_y = self.y + 150
        pygame.draw.circle(screen, KNOB_ACCENT, (knob_x, knob_y), 35)
        pygame.draw.circle(screen, KNOB_COLOR, (knob_x, knob_y), 30)
        pygame.draw.rect(screen, KNOB_ACCENT, 
                         (knob_x - 25, knob_y - 5, 50, 10), border_radius=5)
        
        # Dibujar la ranura de salida
        pygame.draw.rect(screen, CHUTE_COLOR, 
                         (self.x - 50, self.y + self.height//2 - 30, 100, 30))
        
        # Dibujar chicles dispensados
        for gum in self.dispensed_gums:
            gum.draw()
            
        # Dibujar el contador
        font = pygame.font.SysFont(None, 36)
        counter_text = font.render(f"Chicles: {self.counter}", True, TEXT_COLOR)
        screen.blit(counter_text, (self.x - 50, self.y + self.height//2 + 20))
        
        # Dibujar instrucciones
        font = pygame.font.SysFont(None, 28)
        instruction_text = font.render("Haz clic en la perilla para dispensar un chicle", True, TEXT_COLOR)
        screen.blit(instruction_text, (WIDTH//2 - instruction_text.get_width()//2, HEIGHT - 40))
        
        # Dibujar el color seleccionado
        pygame.draw.circle(screen, self.selected_color, (self.x - 120, self.y + 150), 20)
        color_text = font.render("Color seleccionado", True, TEXT_COLOR)
        screen.blit(color_text, (self.x - 150, self.y + 180))
    
    def update(self):
        if self.knob_rotating:
            self.knob_angle += 20
            if self.knob_angle >= 360:
                self.knob_angle = 0
                self.knob_rotating = False
                
        for gum in self.gum_balls:
            gum.update()
            
        for gum in self.dispensed_gums:
            gum.update()
            
        self.dispensed_gums = [gum for gum in self.dispensed_gums if gum.y < HEIGHT - 40 or gum.falling]
    
    def dispense_gum(self):
        if not self.knob_rotating:
            self.knob_rotating = True
            self.counter += 1
            
            new_gum = GumBall(self.x, self.y + self.height//2 - 40, self.selected_color)
            new_gum.falling = True
            self.dispensed_gums.append(new_gum)
            
            self.selected_color = random.choice(GUM_COLORS)
            
            if self.gum_balls:
                self.gum_balls.pop()
            
            if self.counter % 3 == 0 and len(self.gum_balls) < 12:
                self.gum_balls.append(GumBall(
                    self.x - 50 + random.randint(-70, 70),
                    self.y - 180,
                    random.choice(GUM_COLORS)
                ))
    
    def is_knob_clicked(self, pos):
        knob_x = self.x + 100
        knob_y = self.y + 150
        distance = ((pos[0] - knob_x)**2 + (pos[1] - knob_y)**2)**0.5
        return distance <= 30

# Crear el dispensador
dispenser = GumDispenser()

# Bucle principal
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if dispenser.is_knob_clicked(event.pos):
                    dispenser.dispense_gum()
    
    # Actualizar
    dispenser.update()
    
    # Dibujar
    screen.fill(BACKGROUND)
    dispenser.draw()
    
    # Actualizar pantalla
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()