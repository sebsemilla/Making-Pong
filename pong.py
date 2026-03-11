import turtle

wn = turtle.Screen()
wn.title("Pong")
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

# Paddle A
pod_a = turtle.Turtle()
pod_a.speed(0)
pod_a.shape("square")
pod_a.color("white")
pod_a.penup()
# ubicacion del pod 
pod_a.goto(-350, 0)
pod_a.shapesize(stretch_wid=7, stretch_len=1)

# Paddle B
pod_b = turtle.Turtle()
pod_b.speed(0)
pod_b.shape("square")
pod_b.shapesize(stretch_wid=7, stretch_len=1)
pod_b.color("white")
pod_b.penup()
# ubicacion del pod 
pod_b.goto(350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
# ubicacion del pod 
ball.goto(0, 0)

PADDLE_WIDTH = 20   # ancho interno de la forma “square
PADDLE_HEIGHT = 100  # 5 * 20 (stretch_wid=5)  → 5 * 20 = 100 píxeles

# Pelota
BALL_SIZE = 20  

# velocidad que usará la pelota cuando empiece a jugar
INIT_DX = 0.3
INIT_DY = 0.3

ball.dx = 0          # arrancamos detenidos
ball.dy = 0
game_state = "paused" # Estado inicial pausado hasta la cuenta atrás
input_enabled = False
winner = None
_last_dx = 0
_last_dy = 0

# Score
score_a = 0
score_b = 0


# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.goto(0, 260)
pen.write("Player A: 0       Player B: 0", align="center", font=("courier", 24, "normal"))

# Pen
sign = turtle.Turtle()
sign.speed(0)
sign.color("white")
sign.penup()
sign.hideturtle()
sign.goto(0, 0)

# ---------- Contador visual ----------
counter = turtle.Turtle()
counter.hideturtle()
counter.penup()
counter.color("white")
counter.goto(0, 100)

# Funciones de movimiento
def pod_a_up():
    if input_enabled and game_state == "running":
        y = pod_a.ycor()
        y += 20
        pod_a.sety(y)

def pod_a_down():
    if input_enabled and game_state == "running":
        y = pod_a.ycor()
        y -= 20
        pod_a.sety(y)

def pod_b_up():
    if input_enabled and game_state == "running":
        y = pod_b.ycor()
        y += 20
        pod_b.sety(y)

def pod_b_down():
    if input_enabled and game_state == "running":
        y = pod_b.ycor()
        y -= 20
        pod_b.sety(y)

def clear_message():
    sign.clear()

def activate_ball_movement():
    """Función auxiliar para activar el movimiento después de la cuenta atrás."""
    global game_state, input_enabled
    # Limpiar el mensaje "Go!"
    counter.clear()
    clear_message()

    # Activar el movimiento
    if winner == "A":
        ball.dx = abs(INIT_DX)
    else:
        ball.dx = -abs(INIT_DX)
    ball.dy = INIT_DY
    
    game_state = "running"
    input_enabled = True
    # El bucle principal ahora permitirá el movimiento porque game_state es "running"

# ---------- Cuenta atrás ----------
def start_countdown(seconds=3):
    if seconds > 0:
        counter.clear()
        counter.write(str(seconds), align="center",
                      font=("Arial", 48, "bold"))
        wn.ontimer(lambda: start_countdown(seconds - 1), 1000)
    else:
        counter.clear()
        counter.write("Go!", align="center",
                      font=("Arial", 48, "bold"))
        
        wn.ontimer(activate_ball_movement, 500)

def show_ready():
    # Limpiar cualquier mensaje previo primero
    clear_message() 
    sign.write("Ready..", align="center", font=("Courier", 24, "normal"))
    # Esperar 1s antes de iniciar la cuenta atrás
    wn.ontimer(start_countdown, 1000)

def restart_round():
    global game_state, input_enabled
     # Limpiar el contador de cuenta atrás
    counter.clear()
    # Limpiar el mensaje de estado ANTES de escribir el nuevo
    clear_message()

    ball.goto(0, 0)
    # La pelota sale hacia el rival del que acaba de ganar
    ball.dx = 0
    ball.dy = 0
    game_state = "paused" # Estado intermedio mientras se muestra "Ready.."
    input_enabled = False
    show_ready()

def ball_stop():
    global _last_dx, _last_dy, game_state, input_enabled
    if game_state != "running":
        return                      # ya está pausada → ignoramos
    # Guarda la velocidad actual antes de detenerse
    _last_dx = ball.dx
    _last_dy = ball.dy
    ball.dx = 0
    ball.dy = 0
    game_state = "paused"
    input_enabled = True
    sign.write("⚡️ Pelota pausada")
    wn.ontimer(sign.clear, 1000)

def ball_resume():
    """Reanuda la partida SOLO si está en estado 'paused'."""
    global game_state, input_enabled
    if not input_enabled:          # no aceptamos entrada en modo scoring
        return
    if game_state != "paused":
        return                      # si no está pausada, no hacemos nada
    ball.dx = _last_dx
    ball.dy = _last_dy
    game_state = "running"
    sign.write("⚡️ Pelota reanudada")
    wn.ontimer(sign.clear, 1000)


def is_collision(ball, paddle):
    # 1 Coordenadas de los centros
    dx = abs(ball.xcor() - paddle.xcor())
    dy = abs(ball.ycor() - paddle.ycor())
    return (dx < (PADDLE_WIDTH/2 + BALL_SIZE/2) and
            dy < (PADDLE_HEIGHT/2 + BALL_SIZE/2))

def bounce_off(paddle):
    """Ejecuta el rebote contra la paleta que se le pase."""
    if paddle == pod_a:                     # caso A
        ball.setx(paddle.xcor() + (PADDLE_WIDTH/2 + BALL_SIZE/2))
    else:                                   # caso B (pod_b)
        ball.setx(paddle.xcor() - (PADDLE_WIDTH/2 + BALL_SIZE/2))
    ball.dx *= -1                      # invertir la dirección horizontal

# Interaccion con keyboard
wn.listen()
wn.onkeypress(pod_a_up, "w")
wn.onkeypress(pod_a_down, "s")
wn.onkeypress(pod_b_up, "Up")
wn.onkeypress(pod_b_down, "Down")
wn.onkeypress(ball_stop, "space")
wn.onkeypress(ball_resume, "r")

# Iniciar la cuenta atrás antes del bucle principal
start_countdown(3)

# Main game loop
while True:
    #
    wn.update()

    # Solo mover si el estado es "running"
    if game_state == "running":
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

        # Rebotes en paredes superior/inferior
        if ball.ycor() > 290:
            ball.sety(290)
            ball.dy *= -1
        if ball.ycor() < -290:
            ball.sety(-290)
            ball.dy *= -1
        
        # Colisiones con paletas
        if is_collision(ball, pod_a):
            bounce_off(pod_a)
        if is_collision(ball, pod_b):
            bounce_off(pod_b)

    # Detectar puntos (funciona independientemente del estado)
    if ball.xcor() > 390:
        score_a += 1
        pen.clear()
        pen.write(f"Player A: {score_a}        Player B: {score_b}", align="center", font=("courier", 24, "normal"))
        game_state = "scoring"
        input_enabled = False
        clear_message()
        sign.write("Player A wins", align="center", font=("courier", 14, "normal"))
        wn.ontimer(restart_round, 1500)
        ball.goto(0, 0)
        ball.dx = 0
        ball.dy = 0
    
    if ball.xcor() < -390:
        score_b += 1
        pen.clear()
        pen.write(f"Player A: {score_a}        Player B: {score_b}", align="center", font=("courier", 24, "normal"))
        game_state = "scoring"
        input_enabled = False
        clear_message()
        sign.write("Player B wins", align="center", font=("courier", 14, "normal"))
        wn.ontimer(restart_round, 1500)
        ball.goto(0, 0)
        ball.dx = 0
        ball.dy = 0
    