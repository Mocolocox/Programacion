import tkinter as tk
from tkinter import messagebox
import random
# Importamos el diccionario unificado
from banco_preguntas import BANCO_PREGUNTAS 

class JuegoPreguntados:
    def __init__(self, root):
        self.root = root
        self.root.title("Preguntados - Modo Experto")
        self.root.geometry("500x400")
        
        # Estado del juego simulado (en tu juego real esto cambiará dinámicamente)
        self.nivel_actual = "facil" 
        
        # Botón que simula el fin del giro de la ruleta de tu colega
        self.btn_ruleta_simulada = tk.Button(
            root, 
            text="Simular parada de Ruleta (Ciberseguridad)", 
            command=lambda: self.mostrar_pregunta_ruleta("Ciberseguridad"),
            bg="#4CAF50", fg="white", font=("Arial", 12, "bold")
        )
        self.btn_ruleta_simulada.pack(pady=50)

    def mostrar_pregunta_ruleta(self, categoria_seleccionada):
        """Esta función se llama automáticamente cuando la ruleta se detiene"""
        
        # 1. Obtener la lista de preguntas disponibles para la categoría y dificultad
        lista_preguntas = BANCO_PREGUNTAS[categoria_seleccionada][self.nivel_actual]
        
        if not lista_preguntas:
            messagebox.showinfo("Fin", f"¡Te quedaste sin preguntas de {categoria_seleccionada}!")
            return
            
        # 2. Seleccionar una pregunta al azar
        item_pregunta = random.choice(lista_preguntas)
        
        # 3. Lanzar la ventana emergente con la pregunta (Toplevel)
        self.ventana_pregunta(item_pregunta, categoria_seleccionada)

    def ventana_pregunta(self, item_pregunta, categoria):
        # Crear ventana secundaria sobre la ruleta
        ventana = tk.Toplevel(self.root)
        ventana.title(f"Categoría: {categoria} [{self.nivel_actual.upper()}]")
        ventana.geometry("450x350")
        ventana.grab_set() # Bloquea la ruleta de fondo hasta que responda
        
        # Enunciado de la pregunta
        lbl_pregunta = tk.Label(
            ventana, 
            text=item_pregunta["pregunta"], 
            font=("Arial", 12, "bold"), 
            wraplength=400, justify="center"
        )
        lbl_pregunta.pack(pady=20)
        
        # Generar dinámicamente los botones de las opciones
        for indice, opcion in enumerate(item_pregunta["opciones"]):
            btn_opcion = tk.Button(
                ventana, 
                text=opcion, 
                font=("Arial", 10),
                width=40,
                pady=5,
                # Usamos una función lambda con argumentos predeterminados (i=indice) 
                # para que recuerde exactamente qué botón está presionando el usuario.
                command=lambda i=indice: self.verificar_respuesta(i, item_pregunta["correcta"], ventana)
            )
            btn_opcion.pack(pady=5)

    def verificar_respuesta(self, opcion_elegida, opcion_correcta, ventana_cerrar):
        if opcion_elegida == opcion_correcta:
            messagebox.showinfo("¡Correcto!", "¡Excelente! Sumas puntos.")
            # Aquí sumarías puntos a la lógica global del juego
        else:
            messagebox.showerror("Incorrecto", "Lástima, esa no era la respuesta correcta.")
            
        ventana_cerrar.destroy() # Cerramos la ventana de la pregunta y vuelve a la ruleta

# Ejecución de la App
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoPreguntados(root)
    root.mainloop()