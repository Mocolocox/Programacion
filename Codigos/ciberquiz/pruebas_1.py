import random
import tkinter as tk

# =========================
# VENTANA
# =========================

ventana = tk.Tk()
ventana.title("Trivia de Ciberseguridad")
ventana.geometry("900x600")
ventana.config(bg="#1e1e1e")

# =========================
# PREGUNTAS
# =========================

categorias = {

    "Malware": [
        {
            "pregunta": "¿Qué es un malware?",
            "opciones": {
                "A": "Programa malicioso",
                "B": "Antivirus",
                "C": "Hardware",
                "D": "Router"
            },
            "correcta": "A"
        }
    ],

    "Phishing": [
        {
            "pregunta": "¿Qué busca el phishing?",
            "opciones": {
                "A": "Mejorar internet",
                "B": "Robar datos",
                "C": "Actualizar Windows",
                "D": "Aumentar FPS"
            },
            "correcta": "B"
        }
    ],

    "Contraseñas": [
        {
            "pregunta": "¿Cuál es una contraseña segura?",
            "opciones": {
                "A": "123456",
                "B": "password",
                "C": "M@t!4s#89X",
                "D": "abc123"
            },
            "correcta": "C"
        }
    ],

    "Firewalls": [
        {
            "pregunta": "¿Qué hace un firewall?",
            "opciones": {
                "A": "Bloquea accesos no autorizados",
                "B": "Aumenta FPS",
                "C": "Descarga juegos",
                "D": "Limpia teclado"
            },
            "correcta": "A"
        }
    ],

    "Ataques informáticos": [
        {
            "pregunta": "¿Qué es un ataque DDoS?",
            "opciones": {
                "A": "Antivirus",
                "B": "Ataque que satura servidores",
                "C": "Hardware",
                "D": "Navegador"
            },
            "correcta": "B"
        }
    ]
}

# =========================
# LISTA DE PREGUNTAS
# =========================

preguntas = []

for categoria, lista in categorias.items():

    for pregunta in lista:

        pregunta["categoria"] = categoria
        preguntas.append(pregunta)

random.shuffle(preguntas)

# =========================
# VARIABLES
# =========================

indice = 0

jugador_actual = 1

puntos_j1 = 0
puntos_j2 = 0

# =========================
# TITULO
# =========================

titulo = tk.Label(
    ventana,
    text="CIBERQUIZ",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

titulo.pack(pady=10)

# =========================
# TURNO
# =========================

turno_label = tk.Label(
    ventana,
    text="Turno: Jugador 1",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="orange"
)

turno_label.pack()

# =========================
# PUNTAJES
# =========================

puntaje_label = tk.Label(
    ventana,
    text="Jugador 1: 0 | Jugador 2: 0",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)

puntaje_label.pack(pady=10)

# =========================
# CATEGORIA
# =========================

categoria_label = tk.Label(
    ventana,
    text="",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="lime"
)

categoria_label.pack(pady=10)

# =========================
# PREGUNTA
# =========================

pregunta_label = tk.Label(
    ventana,
    text="",
    wraplength=700,
    font=("Arial", 18),
    bg="#1e1e1e",
    fg="white"
)

pregunta_label.pack(pady=20)

# =========================
# RESULTADO
# =========================

resultado_label = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e"
)

resultado_label.pack(pady=10)

# =========================
# FUNCIONES
# =========================

def actualizar_puntajes():

    puntaje_label.config(
        text=f"Jugador 1: {puntos_j1} | Jugador 2: {puntos_j2}"
    )

def cambiar_turno():

    global jugador_actual

    if jugador_actual == 1:
        jugador_actual = 2
    else:
        jugador_actual = 1

    turno_label.config(
        text=f"Turno: Jugador {jugador_actual}"
    )

def mostrar_pregunta():

    global indice

    if indice < len(preguntas):

        pregunta_actual = preguntas[indice]

        categoria_label.config(
            text=f"Categoría: {pregunta_actual['categoria']}"
        )

        pregunta_label.config(
            text=pregunta_actual["pregunta"]
        )

        boton_a.config(
            text=f"A) {pregunta_actual['opciones']['A']}"
        )

        boton_b.config(
            text=f"B) {pregunta_actual['opciones']['B']}"
        )

        boton_c.config(
            text=f"C) {pregunta_actual['opciones']['C']}"
        )

        boton_d.config(
            text=f"D) {pregunta_actual['opciones']['D']}"
        )

    else:

        ganador = ""

        if puntos_j1 > puntos_j2:
            ganador = "🏆 Ganó el Jugador 1"
        elif puntos_j2 > puntos_j1:
            ganador = "🏆 Ganó el Jugador 2"
        else:
            ganador = "🤝 Empate"

        pregunta_label.config(
            text=f"Juego terminado\n\n{ganador}"
        )

        categoria_label.config(text="")
        resultado_label.config(text="")

        boton_a.pack_forget()
        boton_b.pack_forget()
        boton_c.pack_forget()
        boton_d.pack_forget()

def verificar_respuesta(respuesta):

    global indice
    global puntos_j1
    global puntos_j2

    correcta = preguntas[indice]["correcta"]

    # RESPUESTA CORRECTA
    if respuesta == correcta:

        resultado_label.config(
            text="✅ Correcto",
            fg="lime"
        )

        if jugador_actual == 1:
            puntos_j1 += 10
        else:
            puntos_j2 += 10

        actualizar_puntajes()

    # RESPUESTA INCORRECTA
    else:

        resultado_label.config(
            text=f"❌ Incorrecto | Correcta: {correcta}",
            fg="red"
        )

        cambiar_turno()

    indice += 1

    ventana.after(1200, mostrar_pregunta)

# =========================
# BOTONES
# =========================

boton_a = tk.Button(
    ventana,
    width=50,
    height=2,
    font=("Arial", 12),
    command=lambda: verificar_respuesta("A")
)

boton_b = tk.Button(
    ventana,
    width=50,
    height=2,
    font=("Arial", 12),
    command=lambda: verificar_respuesta("B")
)

boton_c = tk.Button(
    ventana,
    width=50,
    height=2,
    font=("Arial", 12),
    command=lambda: verificar_respuesta("C")
)

boton_d = tk.Button(
    ventana,
    width=50,
    height=2,
    font=("Arial", 12),
    command=lambda: verificar_respuesta("D")
)

boton_a.pack(pady=5)
boton_b.pack(pady=5)
boton_c.pack(pady=5)
boton_d.pack(pady=5)

# =========================
# INICIO
# =========================

mostrar_pregunta()

ventana.mainloop()