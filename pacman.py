import pygame
import sys
import random
import copy
import os

# Inicializar Pygame
pygame.init()

# Configuración de la ventana
ANCHO, ALTO = 560, 620
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("🟡 PAC-MAN Completo 👻")

# Colores
NEGRO = (0, 0, 0)
AMARILLO = (255, 255, 0)
AZUL = (0, 0, 255)
ROJO = (255, 0, 0)
ROSA = (255, 184, 255)
CYAN = (0, 255, 255)
NARANJA = (255, 184, 82)
BLANCO = (255, 255, 255)
AZUL_OSCURO = (33, 33, 222)
VERDE = (0, 255, 0)

# Tamaño de celda
CELDA = 20

# Laberinto original (0=vacío, 1=pared, 2=punto, 3=power-up)
LABERINTO_ORIGINAL = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1],
    [1,3,1,1,1,1,2,1,1,1,1,1,2,1,1,2,1,1,1,1,1,2,1,1,1,1,3,1],
    [1,2,1,1,1,1,2,1,1,1,1,1,2,1,1,2,1,1,1,1,1,2,1,1,1,1,2,1],
    [1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1],
    [1,2,1,1,1,1,2,1,1,2,1,1,1,1,1,1,1,1,2,1,1,2,1,1,1,1,2,1],
    [1,2,2,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,2,2,1],
    [1,1,1,1,1,1,2,1,1,1,1,1,2,1,1,2,1,1,1,1,1,2,1,1,1,1,1,1],
    [0,0,0,0,0,1,2,1,1,0,0,0,0,0,0,0,0,0,0,1,1,2,1,0,0,0,0,0],
    [1,1,1,1,1,1,2,1,1,0,1,1,1,0,0,1,1,1,0,1,1,2,1,1,1,1,1,1],
    [0,0,0,0,0,0,2,0,0,0,1,0,0,0,0,0,0,1,0,0,0,2,0,0,0,0,0,0],
    [1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1],
    [0,0,0,0,0,1,2,1,1,0,0,0,0,0,0,0,0,0,0,1,1,2,1,0,0,0,0,0],
    [1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1],
    [1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1],
    [1,2,1,1,1,1,2,1,1,1,1,1,2,1,1,2,1,1,1,1,1,2,1,1,1,1,2,1],
    [1,2,2,1,1,1,2,2,2,2,2,2,2,0,0,2,2,2,2,2,2,2,1,1,2,2,2,1],
    [1,1,1,2,1,1,2,1,1,2,1,1,1,1,1,1,1,1,2,1,1,2,1,1,2,1,1,1],
    [1,2,2,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2,2,2,1],
    [1,2,1,1,1,1,1,1,1,1,1,1,2,1,1,2,1,1,1,1,1,1,1,1,1,1,2,1],
    [1,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

# Utilidades de mapas y niveles
def mirror_horizontal(m):
    return [list(reversed(row)) for row in m]

def mirror_vertical(m):
    return list(reversed([row[:] for row in m]))

def build_custom_variant(m):
    v = copy.deepcopy(m)
    # Abrir algunos pasillos seguros para variar rutas (evita bloquear)
    try:
        # Quitar algunas paredes en el centro-superior
        v[6][13] = 0
        v[6][14] = 0
        # Crear atajo lateral izquierdo/derecho simétrico
        v[15][2] = 0
        v[15][25] = 0
        # Mover un par de power-pellets a esquinas internas
        v[2][1] = 2
        v[-3][-2] = 2
        v[1][1] = 3
        v[-2][-2] = 3
    except Exception:
        pass
    return v

# Construir lista de mapas por nivel (1..5)
MAPAS = [
    LABERINTO_ORIGINAL,
    mirror_horizontal(LABERINTO_ORIGINAL),
    mirror_vertical(LABERINTO_ORIGINAL),
    mirror_vertical(mirror_horizontal(LABERINTO_ORIGINAL)),
    build_custom_variant(LABERINTO_ORIGINAL),
]

def cargar_laberinto_por_nivel(n):
    idx = max(1, min(5, n)) - 1
    return copy.deepcopy(MAPAS[idx])

# Clases
class Pacman:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.x_inicio = x
        self.y_inicio = y
        self.vel = 4
        self.direccion = 0  # 0=quieto, 1=arriba, 2=abajo, 3=izq, 4=der
        self.proxima_dir = 0
        self.boca_abierta = 0
        self.vivo = True
        self.invencible = 0
        self.ajuste_snap = 4
        
    def mover(self):
        # Solo cambiar de dirección cuando esté alineado a la grilla
        if self.proxima_dir != 0 and self.proxima_dir != self.direccion and self.alineado_grilla():
            gx = round(self.x / CELDA) * CELDA
            gy = round(self.y / CELDA) * CELDA
            self.x, self.y = gx, gy
            test_x, test_y = self.x, self.y
            if self.proxima_dir == 1:
                test_y -= self.vel
            elif self.proxima_dir == 2:
                test_y += self.vel
            elif self.proxima_dir == 3:
                test_x -= self.vel
            elif self.proxima_dir == 4:
                test_x += self.vel
            if not self.colision_pared(test_x, test_y):
                self.direccion = self.proxima_dir
        
        # Calcular nueva posición basada en la dirección actual
        if self.direccion == 1:
            self.y -= self.vel
        elif self.direccion == 2:
            self.y += self.vel
        elif self.direccion == 3:
            self.x -= self.vel
        elif self.direccion == 4:
            self.x += self.vel
        
        # Verificar colisión después de mover
        if self.colision_pared(self.x, self.y):
            # Revertir movimiento
            if self.direccion == 1:
                self.y += self.vel
            elif self.direccion == 2:
                self.y -= self.vel
            elif self.direccion == 3:
                self.x += self.vel
            elif self.direccion == 4:
                self.x -= self.vel
            # Al chocar, intentar snap a la grilla para evitar rozes
            if self.alineado_casi():
                self.x = round(self.x / CELDA) * CELDA
                self.y = round(self.y / CELDA) * CELDA
                
        # Teleport en los bordes
        if self.x < -10:
            self.x = ANCHO - 10
        elif self.x >= ANCHO:
            self.x = 0
            
        if self.invencible > 0:
            self.invencible -= 1
            
    def colision_pared(self, x, y):
        # Verificar las 4 esquinas del pacman
        esquinas = [
            (int(x // CELDA), int(y // CELDA)),
            (int((x + CELDA - 1) // CELDA), int(y // CELDA)),
            (int(x // CELDA), int((y + CELDA - 1) // CELDA)),
            (int((x + CELDA - 1) // CELDA), int((y + CELDA - 1) // CELDA))
        ]
        
        for c, f in esquinas:
            if 0 <= f < len(laberinto) and 0 <= c < len(laberinto[0]):
                if laberinto[f][c] == 1:
                    return True
        return False
        
    def alineado_grilla(self):
        return (self.x % CELDA == 0) and (self.y % CELDA == 0)

    def alineado_casi(self):
        return (abs(self.x % CELDA) <= self.ajuste_snap or abs((self.x % CELDA) - CELDA) <= self.ajuste_snap) and \
               (abs(self.y % CELDA) <= self.ajuste_snap or abs((self.y % CELDA) - CELDA) <= self.ajuste_snap)

    def resetear(self):
        self.x = self.x_inicio
        self.y = self.y_inicio
        self.direccion = 0
        self.proxima_dir = 0
        
    def dibujar(self, ventana):
        self.boca_abierta = (self.boca_abierta + 1) % 20
        rect = pygame.Rect(self.x, self.y, CELDA, CELDA)
        
        # Parpadeo cuando es invencible
        if self.invencible == 0 or (self.invencible // 5) % 2 == 0:
            pygame.draw.circle(ventana, AMARILLO, rect.center, CELDA // 2)
            
            # Dibujar boca con animación
            if self.boca_abierta < 10:
                if self.direccion == 4 or self.direccion == 0:  # Derecha
                    pygame.draw.polygon(ventana, NEGRO, [
                        rect.center,
                        (rect.centerx + CELDA // 2, rect.centery - CELDA // 4),
                        (rect.centerx + CELDA // 2, rect.centery + CELDA // 4)
                    ])
                elif self.direccion == 3:  # Izquierda
                    pygame.draw.polygon(ventana, NEGRO, [
                        rect.center,
                        (rect.centerx - CELDA // 2, rect.centery - CELDA // 4),
                        (rect.centerx - CELDA // 2, rect.centery + CELDA // 4)
                    ])
                elif self.direccion == 1:  # Arriba
                    pygame.draw.polygon(ventana, NEGRO, [
                        rect.center,
                        (rect.centerx - CELDA // 4, rect.centery - CELDA // 2),
                        (rect.centerx + CELDA // 4, rect.centery - CELDA // 2)
                    ])
                elif self.direccion == 2:  # Abajo
                    pygame.draw.polygon(ventana, NEGRO, [
                        rect.center,
                        (rect.centerx - CELDA // 4, rect.centery + CELDA // 2),
                        (rect.centerx + CELDA // 4, rect.centery + CELDA // 2)
                    ])

class Fantasma:
    def __init__(self, x, y, color, nombre):
        self.x_inicio = x
        self.y_inicio = y
        self.x = x
        self.y = y
        self.color = color
        self.nombre = nombre
        self.vel = 2
        self.direccion = random.choice([1, 2, 3, 4])
        self.asustado = 0
        self.comido = False
        self.timer_cambio = 0
        
    def mover(self, pacman):
        if self.comido:
            # Volver a la casa
            if abs(self.x - self.x_inicio) < 10 and abs(self.y - self.y_inicio) < 10:
                self.comido = False
                self.x = self.x_inicio
                self.y = self.y_inicio
                self.asustado = 0
            else:
                # Ir directo a casa
                dx = self.x_inicio - self.x
                dy = self.y_inicio - self.y
                if abs(dx) > abs(dy):
                    self.direccion = 3 if dx < 0 else 4
                else:
                    self.direccion = 1 if dy < 0 else 2
                    
        elif self.asustado > 0:
            self.asustado -= 1
            # Movimiento aleatorio cuando está asustado
            if random.randint(0, 15) == 0:
                self.direccion = random.choice([1, 2, 3, 4])
        else:
            # IA con modos: chase/scatter según ghost_mode global
            objetivo = self.obtener_objetivo(pacman)
            self.timer_cambio += 1
            if self.timer_cambio > 10:
                self.timer_cambio = 0
                dx = objetivo[0] - self.x
                dy = objetivo[1] - self.y
                # Priorizar eje con mayor distancia
                if abs(dx) > abs(dy):
                    preferidas = [4 if dx > 0 else 3, 2 if dy > 0 else 1]
                else:
                    preferidas = [2 if dy > 0 else 1, 4 if dx > 0 else 3]
                # Añadir alternativas
                for d in [1,2,3,4]:
                    if d not in preferidas:
                        preferidas.append(d)
                # Elegir primera dirección válida que no choque
                for nueva_dir in preferidas:
                    nueva_x, nueva_y = self.x, self.y
                    vel_tmp = self.vel
                    if nueva_dir == 1:
                        nueva_y -= vel_tmp
                    elif nueva_dir == 2:
                        nueva_y += vel_tmp
                    elif nueva_dir == 3:
                        nueva_x -= vel_tmp
                    elif nueva_dir == 4:
                        nueva_x += vel_tmp
                    if not self.colision_pared(nueva_x, nueva_y):
                        self.direccion = nueva_dir
                        break
            
        # Mover en la dirección actual
        nueva_x, nueva_y = self.x, self.y
        velocidad = 4 if self.comido else (1.5 if self.asustado > 0 else self.vel)
        
        if self.direccion == 1:
            nueva_y -= velocidad
        elif self.direccion == 2:
            nueva_y += velocidad
        elif self.direccion == 3:
            nueva_x -= velocidad
        elif self.direccion == 4:
            nueva_x += velocidad
            
        # Verificar colisión antes de mover
        if not self.colision_pared(nueva_x, nueva_y):
            self.x, self.y = nueva_x, nueva_y
        else:
            # Cambiar de dirección si choca
            direcciones_posibles = [1, 2, 3, 4]
            random.shuffle(direcciones_posibles)
            for dir in direcciones_posibles:
                test_x, test_y = self.x, self.y
                if dir == 1:
                    test_y -= velocidad
                elif dir == 2:
                    test_y += velocidad
                elif dir == 3:
                    test_x -= velocidad
                elif dir == 4:
                    test_x += velocidad
                    
                if not self.colision_pared(test_x, test_y):
                    self.direccion = dir
                    break
            
        # Teleport
        if self.x < -10:
            self.x = ANCHO - 10
        elif self.x >= ANCHO:
            self.x = 0
            
    def colision_pared(self, x, y):
        margen = 2
        esquinas = [
            (int((x + margen) // CELDA), int((y + margen) // CELDA)),
            (int((x + CELDA - margen - 1) // CELDA), int((y + margen) // CELDA)),
            (int((x + margen) // CELDA), int((y + CELDA - margen - 1) // CELDA)),
            (int((x + CELDA - margen - 1) // CELDA), int((y + CELDA - margen - 1) // CELDA))
        ]
        
        for c, f in esquinas:
            if 0 <= f < len(laberinto) and 0 <= c < len(laberinto[0]):
                if laberinto[f][c] == 1:
                    return True
        return False
    
    def resetear(self):
        self.x = self.x_inicio
        self.y = self.y_inicio
        self.direccion = random.choice([1, 2, 3, 4])
        self.asustado = 0
        self.comido = False
        
    def dibujar(self, ventana):
        rect = pygame.Rect(self.x, self.y, CELDA, CELDA)
        
        if self.comido:
            # Solo ojos cuando ha sido comido
            pygame.draw.circle(ventana, BLANCO, (rect.centerx - 4, rect.centery - 2), 4)
            pygame.draw.circle(ventana, BLANCO, (rect.centerx + 4, rect.centery - 2), 4)
            pygame.draw.circle(ventana, AZUL, (rect.centerx - 4, rect.centery - 2), 2)
            pygame.draw.circle(ventana, AZUL, (rect.centerx + 4, rect.centery - 2), 2)
        else:
            # Cambiar color si está asustado
            if self.asustado > 0:
                # Parpadear cuando queda poco tiempo
                if self.asustado < 60 and (self.asustado // 10) % 2 == 0:
                    color = BLANCO
                else:
                    color = AZUL_OSCURO
            else:
                color = self.color
            
            # Cuerpo del fantasma
            pygame.draw.circle(ventana, color, (rect.centerx, rect.centery - 3), CELDA // 2)
            pygame.draw.rect(ventana, color, (rect.x, rect.centery - 3, CELDA, CELDA // 2 + 3))
            
            # Picos abajo
            for i in range(3):
                puntos = [
                    (rect.x + i * (CELDA // 3), rect.bottom),
                    (rect.x + i * (CELDA // 3) + CELDA // 6, rect.bottom - 5),
                    (rect.x + (i + 1) * (CELDA // 3), rect.bottom)
                ]
                pygame.draw.polygon(ventana, color, puntos)
            
            # Ojos
            pygame.draw.circle(ventana, BLANCO, (rect.centerx - 4, rect.centery - 2), 4)
            pygame.draw.circle(ventana, BLANCO, (rect.centerx + 4, rect.centery - 2), 4)
            
            # Pupilas
            if self.asustado > 0:
                pygame.draw.circle(ventana, ROJO, (rect.centerx - 4, rect.centery), 2)
                pygame.draw.circle(ventana, ROJO, (rect.centerx + 4, rect.centery), 2)
            else:
                pygame.draw.circle(ventana, AZUL, (rect.centerx - 4, rect.centery - 2), 2)
                pygame.draw.circle(ventana, AZUL, (rect.centerx + 4, rect.centery - 2), 2)

    def obtener_objetivo(self, pacman):
        # Modos globales: 'chase' o 'scatter'
        modo = ghost_mode
        if self.asustado > 0:
            # En asustado evitamos al pacman (mover() ya lo hace aleatorio/lento)
            return (self.x, self.y)
        if modo == 'scatter':
            # Esquinas para cada fantasma
            if self.nombre == 'Blinky':
                return (ANCHO - CELDA, 0)
            if self.nombre == 'Pinky':
                return (0, 0)
            if self.nombre == 'Inky':
                return (ANCHO - CELDA, (len(laberinto)-1) * CELDA)
            # Clyde
            return (0, (len(laberinto)-1) * CELDA)
        # chase por defecto: apuntar a Pac-Man (simplificado)
        return (pacman.x, pacman.y)

# Funciones del juego
def dibujar_laberinto():
    for fila in range(len(laberinto)):
        for col in range(len(laberinto[0])):
            x = col * CELDA
            y = fila * CELDA
            
            if laberinto[fila][col] == 1:
                # Dibujar paredes con efecto 3D
                pygame.draw.rect(ventana, AZUL, (x, y, CELDA, CELDA))
                pygame.draw.rect(ventana, CYAN, (x, y, CELDA, CELDA), 2)
            elif laberinto[fila][col] == 2:
                pygame.draw.circle(ventana, BLANCO, (x + CELDA // 2, y + CELDA // 2), 3)
            elif laberinto[fila][col] == 3:
                # Power-up parpadeante
                if pygame.time.get_ticks() % 500 < 250:
                    pygame.draw.circle(ventana, BLANCO, (x + CELDA // 2, y + CELDA // 2), 6)
                else:
                    pygame.draw.circle(ventana, AMARILLO, (x + CELDA // 2, y + CELDA // 2), 6)

class Fruta:
    def __init__(self):
        self.activa = False
        self.x = 0
        self.y = 0
        self.tiempo = 0
        self.valor = 100

    def aparecer(self):
        # Buscar celdas transitables y elegir una al azar
        celdas = []
        for f in range(len(laberinto)):
            for c in range(len(laberinto[0])):
                if laberinto[f][c] in (0,2,3):
                    celdas.append((c,f))
        if celdas:
            c,f = random.choice(celdas)
            self.x = c * CELDA
            self.y = f * CELDA
            self.tiempo = 60 * 10  # 10 segundos
            self.valor = random.choice([100, 200, 300])
            self.activa = True

    def actualizar(self):
        if self.activa:
            self.tiempo -= 1
            if self.tiempo <= 0:
                self.activa = False

    def dibujar(self, ventana):
        if self.activa:
            # Dibujar como un círculo verde
            pygame.draw.circle(ventana, VERDE, (self.x + CELDA//2, self.y + CELDA//2), 6)

def comer_puntos(pacman, score):
    col = int((pacman.x + CELDA // 2) // CELDA)
    fila = int((pacman.y + CELDA // 2) // CELDA)
    
    if 0 <= fila < len(laberinto) and 0 <= col < len(laberinto[0]):
        if laberinto[fila][col] == 2:
            laberinto[fila][col] = 0
            return score + 10, False
        elif laberinto[fila][col] == 3:
            laberinto[fila][col] = 0
            return score + 50, True
    return score, False

def verificar_victoria():
    for fila in laberinto:
        if 2 in fila or 3 in fila:
            return False
    return True

def reiniciar_laberinto(nivel_actual):
    global laberinto
    laberinto = cargar_laberinto_por_nivel(nivel_actual)
    # Reiniciar contadores dependientes del laberinto

# Inicializar variables globales
nivel = 1
selected_level = 1
laberinto = cargar_laberinto_por_nivel(nivel)

# Inicializar objetos (subir una celda para no quedar bloqueado)
pacman = Pacman(280, 400)
fantasmas = [
    Fantasma(260, 200, ROJO, "Blinky"),
    Fantasma(280, 200, ROSA, "Pinky"),
    Fantasma(280, 240, CYAN, "Inky"),
    Fantasma(300, 240, NARANJA, "Clyde")
]

clock = pygame.time.Clock()
fuente = pygame.font.SysFont("Arial", 24, bold=True)
fuente_grande = pygame.font.SysFont("Arial", 48, bold=True)
fuente_pequena = pygame.font.SysFont("Arial", 18)

score = 0
high_score = 0
vidas = 3
game_over = False
victoria = False
pausa_muerte = 0
game_state = 'menu'  # menu, playing, paused, game_over
mute = False
fruta = Fruta()
pellets_comidos = 0

# Persistencia de high score
try:
    hs_path = os.path.join(os.path.dirname(__file__), 'highscore.txt')
    if os.path.exists(hs_path):
        with open(hs_path, 'r', encoding='utf-8') as f:
            contenido = f.read().strip()
            if contenido.isdigit():
                high_score = int(contenido)
except Exception:
    pass

# Modos de fantasmas
ghost_mode = 'scatter'
ghost_mode_timer = 60 * 7  # 7s scatter inicial
def alternar_modo_fantasmas():
    global ghost_mode, ghost_mode_timer
    if ghost_mode == 'scatter':
        ghost_mode = 'chase'
        ghost_mode_timer = 60 * 20
    else:
        ghost_mode = 'scatter'
        ghost_mode_timer = 60 * 7

# Bucle principal
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Controles globales
            if event.key == pygame.K_m:
                mute = not mute
            # Volver al menú desde cualquier estado con ESC
            if event.key == pygame.K_ESCAPE:
                # Reset al menú sin perder high score
                reiniciar_laberinto(selected_level)
                pacman = Pacman(280, 400)
                fantasmas = [
                    Fantasma(260, 200, ROJO, "Blinky"),
                    Fantasma(280, 200, ROSA, "Pinky"),
                    Fantasma(280, 240, CYAN, "Inky"),
                    Fantasma(300, 240, NARANJA, "Clyde")
                ]
                score = 0
                vidas = 3
                nivel = selected_level
                game_over = False
                victoria = False
                pausa_muerte = 0
                game_state = 'menu'
                fruta = Fruta()
                pellets_comidos = 0
                ghost_mode = 'scatter'
                ghost_mode_timer = 60 * 7
                continue
            if event.key == pygame.K_r:
                # Reinicio rápido desde cualquier estado
                reiniciar_laberinto(nivel)
                pacman = Pacman(280, 400)
                fantasmas = [
                    Fantasma(260, 200, ROJO, "Blinky"),
                    Fantasma(280, 200, ROSA, "Pinky"),
                    Fantasma(280, 240, CYAN, "Inky"),
                    Fantasma(300, 240, NARANJA, "Clyde")
                ]
                score = 0
                vidas = 3
                game_over = False
                victoria = False
                pausa_muerte = 0
                game_state = 'playing'
                fruta = Fruta()
                pellets_comidos = 0
                ghost_mode = 'scatter'
                ghost_mode_timer = 60 * 7
                # Mover hacia arriba por defecto
                pacman.direccion = 1
                pacman.proxima_dir = 1
            # Estados
            if game_state == 'menu':
                # Selección de nivel 1-5
                if event.key in (pygame.K_1, pygame.K_KP1):
                    selected_level = 1
                elif event.key in (pygame.K_2, pygame.K_KP2):
                    selected_level = 2
                elif event.key in (pygame.K_3, pygame.K_KP3):
                    selected_level = 3
                elif event.key in (pygame.K_4, pygame.K_KP4):
                    selected_level = 4
                elif event.key in (pygame.K_5, pygame.K_KP5):
                    selected_level = 5
                elif event.key == pygame.K_PAGEUP:
                    selected_level = max(1, selected_level - 1)
                elif event.key == pygame.K_PAGEDOWN:
                    selected_level = min(5, selected_level + 1)
                elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    # Iniciar partida en el nivel seleccionado
                    nivel = selected_level
                    reiniciar_laberinto(nivel)
                    game_state = 'playing'
                    # Mover hacia arriba por defecto
                    pacman = Pacman(280, 400)
                    # re-crear fantasmas para centrar en el nuevo mapa por seguridad
                    fantasmas = [
                        Fantasma(260, 200, ROJO, "Blinky"),
                        Fantasma(280, 200, ROSA, "Pinky"),
                        Fantasma(280, 240, CYAN, "Inky"),
                        Fantasma(300, 240, NARANJA, "Clyde")
                    ]
                    pacman.direccion = 1
                    pacman.proxima_dir = 1
                # Las flechas/WASD no inician desde el menú; solo Enter/Espacio
            elif game_state == 'playing' and pausa_muerte == 0:
                if event.key == pygame.K_p:
                    game_state = 'paused'
                elif event.key == pygame.K_UP or event.key == pygame.K_w:
                    pacman.proxima_dir = 1
                    if pacman.direccion == 0:
                        pacman.direccion = 1
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    pacman.proxima_dir = 2
                    if pacman.direccion == 0:
                        pacman.direccion = 2
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    pacman.proxima_dir = 3
                    if pacman.direccion == 0:
                        pacman.direccion = 3
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    pacman.proxima_dir = 4
                    if pacman.direccion == 0:
                        pacman.direccion = 4
            elif game_state == 'paused':
                if event.key == pygame.K_p:
                    game_state = 'playing'
            elif game_state == 'game_over':
                if event.key == pygame.K_SPACE:
                    # Reiniciar juego desde game over
                    reiniciar_laberinto(nivel)
                    pacman = Pacman(280, 420)
                    fantasmas = [
                        Fantasma(260, 200, ROJO, "Blinky"),
                        Fantasma(280, 200, ROSA, "Pinky"),
                        Fantasma(280, 240, CYAN, "Inky"),
                        Fantasma(300, 240, NARANJA, "Clyde")
                    ]
                    score = 0
                    vidas = 3
                    game_over = False
                    victoria = False
                    pausa_muerte = 0
                    game_state = 'playing'
                        
    if game_state == 'playing' and not game_over and pausa_muerte == 0:
        # Lectura continua del teclado (además de KEYDOWN)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            pacman.proxima_dir = 1
            if pacman.direccion == 0:
                pacman.direccion = 1
        elif teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            pacman.proxima_dir = 2
            if pacman.direccion == 0:
                pacman.direccion = 2
        elif teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            pacman.proxima_dir = 3
            if pacman.direccion == 0:
                pacman.direccion = 3
        elif teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            pacman.proxima_dir = 4
            if pacman.direccion == 0:
                pacman.direccion = 4

        # Movimiento
        pacman.mover()
        
        # Comer puntos
        score_anterior = score
        score, power_up = comer_puntos(pacman, score)
        if score != score_anterior:
            pellets_comidos += 1
        
        # Actualizar high score
        if score > high_score:
            high_score = score
        
        if power_up:
            pacman.invencible = 300
            for fantasma in fantasmas:
                if not fantasma.comido:
                    fantasma.asustado = 300
        
        # Actualizar modo fantasmas
        ghost_mode_timer -= 1
        if ghost_mode_timer <= 0:
            alternar_modo_fantasmas()

        # Mover fantasmas
        for fantasma in fantasmas:
            fantasma.mover(pacman)
            
            # Colisión con fantasmas (mejorada)
            distancia = ((pacman.x - fantasma.x) ** 2 + (pacman.y - fantasma.y) ** 2) ** 0.5
            if distancia < 18:
                if fantasma.asustado > 0 and not fantasma.comido:
                    fantasma.comido = True
                    score += 200
                elif not fantasma.comido and pacman.invencible == 0:
                    vidas -= 1
                    pausa_muerte = 60
                    
                    if vidas <= 0:
                        game_over = True
                        game_state = 'game_over'
                        # Guardar high score si aplica
                        try:
                            if score >= high_score:
                                with open(hs_path, 'w', encoding='utf-8') as f:
                                    f.write(str(high_score))
                        except Exception:
                            pass
        
        # Victoria
        if verificar_victoria():
            nivel += 1
            if nivel > 5:
                victoria = True
                game_over = True
                game_state = 'game_over'
            else:
                # Siguiente nivel
                reiniciar_laberinto(nivel)
                pacman.resetear()
                for fantasma in fantasmas:
                    fantasma.resetear()
                    fantasma.vel += 0.5
                pellets_comidos = 0
                ghost_mode = 'scatter'
                ghost_mode_timer = 60 * 7

        # Fruta: aparecer según tiempo/pellets
        if not fruta.activa and (pellets_comidos and pellets_comidos % 50 == 0):
            fruta.aparecer()
        fruta.actualizar()
        # Colisión con fruta
        if fruta.activa:
            distf = ((pacman.x - fruta.x) ** 2 + (pacman.y - fruta.y) ** 2) ** 0.5
            if distf < 18:
                score += fruta.valor
                fruta.activa = False
    
    elif pausa_muerte > 0:
        pausa_muerte -= 1
        if pausa_muerte == 0:
            pacman.resetear()
            for fantasma in fantasmas:
                fantasma.resetear()
    
    # Dibujar
    ventana.fill(NEGRO)
    dibujar_laberinto()
    
    if game_state in ('playing', 'paused', 'game_over'):
        if pausa_muerte == 0 or pausa_muerte % 10 < 5:
            pacman.dibujar(ventana)
    
    if game_state in ('playing', 'paused', 'game_over'):
        for fantasma in fantasmas:
            fantasma.dibujar(ventana)
    
    # Dibujar fruta si activa
    if fruta.activa:
        fruta.dibujar(ventana)
    
    # HUD mejorado
    pygame.draw.rect(ventana, AZUL_OSCURO, (0, ALTO - 60, ANCHO, 60))
    pygame.draw.rect(ventana, CYAN, (0, ALTO - 60, ANCHO, 2))
    
    texto_score = fuente.render(f"SCORE: {score}", True, BLANCO)
    texto_high = fuente_pequena.render(f"HIGH: {high_score}", True, AMARILLO)
    texto_nivel = fuente.render(f"NIVEL: {nivel}", True, VERDE)
    texto_modo = fuente_pequena.render(f"MODO: {ghost_mode.upper()}", True, BLANCO)
    texto_mute = fuente_pequena.render("MUTE" if mute else "SOUND", True, BLANCO)

    padding = 10

    # Colocar puntaje a la izquierda
    ventana.blit(texto_score, (10, ALTO - 50))
    ventana.blit(texto_high, (10, ALTO - 25))

    # Colocar NIVEL arriba a la derecha con padding dinámico
    x_nivel = ANCHO - padding - texto_nivel.get_width()
    ventana.blit(texto_nivel, (x_nivel, ALTO - 50))

    # Evitar solapamiento: colocar SOUND/MUTE en el extremo derecho y MODO a su izquierda
    x_mute = ANCHO - padding - texto_mute.get_width()
    x_modo = x_mute - 20 - texto_modo.get_width()
    ventana.blit(texto_modo, (x_modo, ALTO - 25))
    ventana.blit(texto_mute, (x_mute, ALTO - 25))
    
    # Dibujar vidas
    for i in range(vidas):
        pygame.draw.circle(ventana, AMARILLO, (220 + i * 30, ALTO - 30), 10)
    
    # Game Over / Victoria
    if game_state == 'game_over':
        overlay = pygame.Surface((ANCHO, ALTO))
        overlay.set_alpha(200)
        overlay.fill(NEGRO)
        ventana.blit(overlay, (0, 0))
        
        if victoria:
            texto = fuente_grande.render("🎉 ¡VICTORIA! 🎉", True, AMARILLO)
            texto2 = fuente.render(f"Puntuación Final: {score}", True, VERDE)
        else:
            texto = fuente_grande.render("💀 GAME OVER 💀", True, ROJO)
            texto2 = fuente.render(f"Puntuación: {score}", True, BLANCO)
        
        texto_reiniciar = fuente.render("Presiona ESPACIO para reiniciar", True, BLANCO)
        
        ventana.blit(texto, (ANCHO // 2 - texto.get_width() // 2, ALTO // 2 - 80))
        ventana.blit(texto2, (ANCHO // 2 - texto2.get_width() // 2, ALTO // 2 - 20))
        ventana.blit(texto_reiniciar, (ANCHO // 2 - texto_reiniciar.get_width() // 2, ALTO // 2 + 30))

    # Menú de inicio
    if game_state == 'menu':
        overlay = pygame.Surface((ANCHO, ALTO))
        overlay.set_alpha(220)
        overlay.fill(NEGRO)
        ventana.blit(overlay, (0, 0))
        titulo = fuente_grande.render("🟡 PAC-MAN", True, AMARILLO)
        subt = fuente.render("Presiona ENTER para jugar", True, BLANCO)
        ayuda = fuente_pequena.render("Flechas/WASD: mover | P: Pausa | R: Reinicio | M: Mute | ESC: Menú", True, BLANCO)
        # Nivel seleccionado
        txt_sel = fuente.render(f"Nivel seleccionado: {selected_level}", True, VERDE)
        txt_hint = fuente_pequena.render("Cambia con 1-5 o PgUp/PgDn", True, BLANCO)
        ventana.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 160))
        ventana.blit(subt, (ANCHO//2 - subt.get_width()//2, 220))
        ventana.blit(txt_sel, (ANCHO//2 - txt_sel.get_width()//2, 270))
        ventana.blit(txt_hint, (ANCHO//2 - txt_hint.get_width()//2, 310))
        ventana.blit(ayuda, (ANCHO//2 - ayuda.get_width()//2, 350))

    # Pausa overlay
    if game_state == 'paused':
        overlay = pygame.Surface((ANCHO, ALTO))
        overlay.set_alpha(160)
        overlay.fill(NEGRO)
        ventana.blit(overlay, (0, 0))
        texto = fuente_grande.render("PAUSA", True, BLANCO)
        ventana.blit(texto, (ANCHO // 2 - texto.get_width() // 2, ALTO // 2 - 40))
    
    # Mostrar indicador de power-up
    if pacman.invencible > 0:
        texto_power = fuente_pequena.render(f"POWER-UP: {pacman.invencible // 60}s", True, AMARILLO)
        ventana.blit(texto_power, (ANCHO // 2 - 60, 10))
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()