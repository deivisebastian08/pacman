# Pac‑Man en Pygame
 
 Juego tipo arcade implementado con Pygame. Incluye movimiento alineado a grilla, IA básica de fantasmas con modos chase/scatter, fruta de bonus, power‑ups, HUD dinámico y persistencia de récord.
 
 ## Requisitos
 - Python 3.10+
 - Windows 10/11
 
 ## Instalación
 ```powershell
 python -m venv C:\Users\deivi\CascadeProjects\pacman-game\.venv
 C:\Users\deivi\CascadeProjects\pacman-game\.venv\Scripts\Activate.ps1
 python -m pip install --upgrade pip
 pip install -r requirements.txt
 ```
 
 ## Ejecutar
 ```powershell
 python pacman.py
 ```
 
 ## Estructura del proyecto
 - `pacman.py`: código del juego
 - `requirements.txt`: dependencias (pygame)
 - `highscore.txt`: se crea automáticamente para guardar el récord
 
 ## Controles
 - Flechas o WASD: mover
 - Enter/Espacio (menú): empezar partida
 - P: Pausa / Reanudar
 - R: Reinicio rápido (empieza de inmediato)
 - M: Mute (placeholder, sin sonidos aún)
 
 ## Estados del juego
 - menu: pantalla inicial
 - playing: juego activo
 - paused: pausa con overlay
 - game_over: fin de partida con opción a reiniciar
 
 ## Mecánicas implementadas
 - Movimiento Pac‑Man
   - Cambio de dirección al estar alineado a la grilla para precisión tipo arcade.
   - “Snap” a grilla para evitar quedarse atascado en esquinas.
   - Teletransporte horizontal en los bordes.
 - Laberinto y puntos
   - 0 vacío, 1 pared, 2 pellet, 3 power‑pellet.
   - Pellets: +10 puntos. Power‑pellet: +50 y activa estado asustado en fantasmas.
 - Fantasmas
   - Estados: normal, asustado (más lentos), comidos (vuelven a casa acelerados).
   - Modos globales alternados por temporizador: scatter (esquinas) y chase (persigue a Pac‑Man).
 - Fruta de bonus
   - Aparece al comer múltiplos de 50 pellets, dura aprox. 10s.
   - Valor aleatorio: 100/200/300 puntos.
 - HUD dinámico
   - Score, High Score, Nivel, Modo de fantasmas y estado de sonido.
   - Posiciones calculadas para evitar solapamientos (por ejemplo, NIVEL anclado a la derecha según su ancho).
 - Persistencia
   - `highscore.txt` se lee al iniciar y se actualiza cuando se supera el récord al terminar la partida.
 
 ## Consejos de uso
 - Asegúrate de que la ventana tenga foco (clic dentro) para que reciba el teclado.
 - Desde el menú, puedes empezar pulsando Enter/Espacio o una flecha/WASD para iniciar ya moviéndote.
 - Si Pac‑Man no gira de inmediato al pulsar una dirección, espera a que esté centrado en el tile (alineado a grilla).
 
 ## Problemas comunes
 - «No module named pygame» → Instala dependencias con el venv activado:
   ```powershell
   C:\Users\deivi\CascadeProjects\pacman-game\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
 - PowerShell bloquea el activate:
   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```
 - La ventana se cierra o no responde → Ejecuta desde PowerShell para ver el error y revisa que estés en el estado `playing` (no en `menu`/`paused`).
 
 ## Cambios realizados (resumen)
 - Estados de juego: menú, pausa, game over, victoria con overlays.
 - Controles: P/R/M, inicio con Enter/Espacio o flechas/WASD.
 - Movimiento: alineación a grilla y corrección de posición (snap).
 - IA fantasmas: modos chase/scatter temporizados.
 - Fruta: aparición por pellets y puntuación variable.
 - Persistencia: récord en `highscore.txt`.
 - HUD: posiciones dinámicas para evitar solapamientos; NIVEL anclado a la derecha.
