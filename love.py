import turtle
import math
import tkinter as tk
import pygame
import subprocess
import sys
import os

# ╔══════════════════════════════════════════════════════╗
# ║                   CONFIGURACIÓN                      ║
# ╚══════════════════════════════════════════════════════╝

# ── Audio ──────────────────────────────────────────────
AUDIO_FILE      = "Calidez.mp3"   # nombre del archivo de música (yo amo esa cancion xD)
VOLUMEN_INICIAL = 50              # volumen inicial (0 a 100)

# ── Texto animado ──────────────────────────────────────
MENSAJE = (
    "Hola, ¿qué tal? Mi nombre es Jheremy. Aquí puedes editar tu mensaje. "
    "Recuerda que el mensaje podrá ocupar todo el espacio disponible "
    "hasta llegar al ras de la ventana. En caso de que se exceda, "
    "el texto no se mostrará completamente en pantalla."
)
CHARS_POR_LINEA = 55   # máximo de caracteres por línea (corta por palabras)
VELOCIDAD_TEXTO = 70   # ms entre cada carácter (menor = más rápido)

# ── Velocidades de dibujo ──────────────────────────────
VELOCIDAD_CORAZON = 80   # ms entre cada punto del corazón (menor = más rápido)
VELOCIDAD_ARBOL   = 5   # ms entre cada paso del árbol   (menor = más rápido)

# ── Letras sincronizadas ───────────────────────────────
LYRICS = [ # RECUERDA: el primer valor es el tiempo (en segundos) en el que aparecerá, y el segundo valor es el texto que se mostrará.
    #LYRICS DE EJEMPLO
    (0,    ""),
    (0.8,  "Lofa Base\n(you can fall asleep in my arms)"),
    (5.4,  "Y Lo Con\n(if you want to)"),
    (10.2, "Ide\n(we can do)"),
    (14,   "(Whatever you want to)\n come on, babe"),
    (18.3, "Si te soy sincero me siento como un bebé"),
    (20,   "Son cosas que me pasan cuando yo estoy con usted"),
    (22.6, "Me pongo nervioso cuando me voltea a ver"),
    (24.6, "Vivamos el presente y planeemos el después"),
    (26.9, "Le hablé'e ti a mi gato y te quiere conocer"),
    (29,   "Hablemos hasta cuando veamos el sol nacer"),
    (31,   "Enciendes una llama que me hace arder"),
    (33.5, "Contigo yo muestro mi verdadero ser"),
    (35.3, "Puede ser\nQue nos juntemos alguna vez"),
    (37.8, "A comer galletas y tomar café"),
    (40,   "No sé si queres, podemos ir a ver"),
    (42.2, "En un parque como pasa el atardecer"),
    (44.3, "No existe alguien más perfecta que vos"),
    (46.6, "Me pusiste a replantearme la existencia de Dios"),
    (48.8, "Yo sé que sonara raro a lo mejor"),
    (50.6, "Pero por tu perfección pensé que hasta eras vos"),
    (56.7, "Hasta pense que eras vos..."),
    (60.2,   ""),
]

# ╔══════════════════════════════════════════════════════╗
# ║               FIN DE CONFIGURACIÓN                   ║
# ╚══════════════════════════════════════════════════════╝


# ── Path Config ─────────────────────────────────────────

def resource_path(name):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)

# ── Audio init ─────────────────────────────────────────
pygame.mixer.init()
pygame.mixer.music.load(resource_path(AUDIO_FILE))
pygame.mixer.music.set_volume(VOLUMEN_INICIAL / 100)
pygame.mixer.music.play(0)  # 0 = una sola vez, sin loop


# ── Widget de letras ───────────────────────────────────
def create_lyrics_widget(lyrics):
    root = turtle.Screen().getcanvas().winfo_toplevel()

    frame = tk.Frame(root, bg="#1a1a1a", bd=1, relief="solid")
    frame.place(relx=0.0, rely=0.0, anchor="nw", x=10, y=10)

    label = tk.Label(
        frame, text="", bg="#1a1a1a", fg="white",
        font=("Arial", 13, "bold"), justify="left",
        padx=10, pady=8, wraplength=280
    )
    label.pack()

    current_index = {"i": -1}
    active = {"running": True}

    def update_lyrics():
        if not active["running"]:
            return
        try:
            pos = pygame.mixer.music.get_pos() / 1000.0
            idx = 0
            for i, (t, _) in enumerate(lyrics):
                if pos >= t:
                    idx = i
            if idx != current_index["i"]:
                current_index["i"] = idx
                label.config(text=lyrics[idx][1])
        except pygame.error:
            return
        root.after(200, update_lyrics)

    update_lyrics()
    return active


# ── Widget de volumen ──────────────────────────────────
def create_volume_widget(volumen_inicial):
    root = turtle.Screen().getcanvas().winfo_toplevel()

    frame = tk.Frame(root, bg="#1a1a1a", bd=1, relief="solid")
    frame.place(relx=1.0, rely=0.0, anchor="ne", x=-10, y=10)

    muted = {"state": False, "prev_vol": volumen_inicial / 100}

    def on_volume_change(val):
        if not muted["state"]:
            vol = float(val) / 100
            muted["prev_vol"] = vol
            pygame.mixer.music.set_volume(vol)
            vol_label.config(text=f"{int(float(val))}%")

    def toggle_mute():
        if muted["state"]:
            muted["state"] = False
            pygame.mixer.music.set_volume(muted["prev_vol"])
            slider.set(muted["prev_vol"] * 100)
            mute_btn.config(text="🔊")
        else:
            muted["state"] = True
            muted["prev_vol"] = float(slider.get()) / 100
            pygame.mixer.music.set_volume(0)
            mute_btn.config(text="🔇")

    top_row = tk.Frame(frame, bg="#1a1a1a")
    top_row.pack(padx=8, pady=(6, 2))

    mute_btn = tk.Button(
        top_row, text="🔊", bg="#1a1a1a", fg="white",
        bd=0, font=("Arial", 14), cursor="hand2",
        activebackground="#1a1a1a", activeforeground="white",
        command=toggle_mute
    )
    mute_btn.pack(side="left")

    vol_label = tk.Label(
        top_row, text=f"{volumen_inicial}%", bg="#1a1a1a",
        fg="white", font=("Arial", 10, "bold")
    )
    vol_label.pack(side="left", padx=(4, 0))

    slider = tk.Scale(
        frame, from_=0, to=100, orient="horizontal",
        length=120, bg="#1a1a1a", fg="white",
        highlightthickness=0, troughcolor="#444",
        activebackground="#8402fd", sliderrelief="flat",
        bd=0, showvalue=False, command=on_volume_change
    )
    slider.set(volumen_inicial)
    slider.pack(padx=8, pady=(0, 6))


# ── Botón Reiniciar ────────────────────────────────────
def create_restart_button(lyrics_active):
    root = turtle.Screen().getcanvas().winfo_toplevel()

    def restart():
        btn.config(state="disabled")
        lyrics_active["running"] = False
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except pygame.error:
            pass

        def launch_and_exit():
            if getattr(sys, 'frozen', False):
                subprocess.Popen(
                    [sys.executable],
                    creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
                )
            else:
                subprocess.Popen([sys.executable] + sys.argv)
            root.destroy()

        root.after(500, launch_and_exit)  # espera a que pygame libere todo antes de lanzar

    btn = tk.Button(
        root, text="🔄 Reiniciar", bg="#8402fd", fg="white",
        font=("Arial", 11, "bold"), bd=0, padx=12, pady=6,
        cursor="hand2", activebackground="#6a00cc", activeforeground="white",
        relief="flat", command=restart
    )
    btn.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)


# ── Texto animado ──────────────────────────────────────
def writerfun(texto, max_chars_line, velocidad):
    writer = turtle.Turtle()
    writer.hideturtle()
    writer.color("white")
    writer.penup()

    x, y = 0, -200
    line_height = 25

    # Divide respetando palabras completas
    words = texto.split(" ")
    lines = []
    current_line = ""
    for word in words:
        if len(current_line) + len(word) + (1 if current_line else 0) <= max_chars_line:
            current_line += (" " if current_line else "") + word
        else:
            if current_line:
                lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)

    texto_limpio = "\n".join(lines)
    i = 0

    def escribir():
        nonlocal i
        if i <= len(texto_limpio):
            writer.clear()
            current_text = texto_limpio[:i]
            split_lines = current_text.split("\n")
            for idx, line in enumerate(split_lines):
                writer.goto(x, y - idx * line_height)
                writer.write(line, align="center", font=("Arial", 16, "bold"))
            i += 1
            turtle.ontimer(escribir, velocidad)

    escribir()


# ── Árbol ──────────────────────────────────────────────
def tree(t, i, velocidad, on_done=None):
    pasos = []

    def build(size, angle_offset):
        if size < 10:
            return
        pasos.append(('forward', size))
        pasos.append(('left', 30))
        build(size * 0.7, angle_offset)
        pasos.append(('right', 60))
        build(size * 0.7, angle_offset)
        pasos.append(('left', 30))
        pasos.append(('backward', size))

    build(i, 0)
    idx = 0

    def paso():
        nonlocal idx
        if idx < len(pasos):
            accion, valor = pasos[idx]
            if accion == 'forward':    t.forward(valor)
            elif accion == 'backward': t.backward(valor)
            elif accion == 'left':     t.left(valor)
            elif accion == 'right':    t.right(valor)
            idx += 1
            turtle.ontimer(paso, velocidad)
        else:
            if on_done:
                on_done()

    paso()


# ── Corazón ────────────────────────────────────────────
def heart1(k):
    return 15 * math.sin(k)**3

def heart2(k):
    return 12*math.cos(k) - 5*math.cos(2*k) - 2*math.cos(3*k) - math.cos(4*k)

def executeheart(t, scale, velocidad, on_done=None):
    total = 300
    i = 0

    def paso():
        nonlocal i
        if i < total:
            t.goto(heart1(i) * 20 * scale, heart2(i) * 20 * scale)
            t.color("#8402fd")
            t.goto(0, 0)
            i += 1
            turtle.ontimer(paso, velocidad)
        else:
            if on_done:
                on_done()

    paso()


# ── Dibujo principal ───────────────────────────────────
def draw_all():
    turtle.tracer(1, 0)
    executeheart(t, scale, VELOCIDAD_CORAZON, on_done=lambda: (
        turtle.tracer(0, 0),
        tree(t, 100, VELOCIDAD_ARBOL),
        turtle.update()
    ))
    writerfun(MENSAJE, CHARS_POR_LINEA, VELOCIDAD_TEXTO)


# ── Inicialización ─────────────────────────────────────
screen = turtle.Screen()
screen.bgcolor("black")

create_volume_widget(VOLUMEN_INICIAL)
lyrics_active = create_lyrics_widget(LYRICS)
create_restart_button(lyrics_active)

turtle.tracer(0, 0)
scale = 0.5
t = turtle.Turtle()
t.color("brown")
t.pensize(2)
t.left(90)
t.speed(0)
t.backward(100)
turtle.update()

screen.ontimer(draw_all, 300)
turtle.done()