import numpy as np
import tkinter as tk
from tkinter import messagebox

class JuegoDeLaVida:
    def __init__(self, root, filas=30, columnas=40):
        self.root = root
        self.filas = filas
        self.columnas = columnas
        self.cell_size = 15
        self.pausa = True
        
        self.canvas = tk.Canvas(root, 
                              width=self.columnas*self.cell_size, 
                              height=self.filas*self.cell_size,
                              bg='white')
        self.canvas.pack()
        
        # Botones
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack()
        
        tk.Button(self.btn_frame, text="Iniciar/Pausar", command=self.toggle_pausa).pack(side=tk.LEFT)
        tk.Button(self.btn_frame, text="Reiniciar", command=self.reiniciar).pack(side=tk.LEFT)
        tk.Button(self.btn_frame, text="Aleatorio", command=self.aleatorio).pack(side=tk.LEFT)
        
        # Matriz del juego (0 = muerto, 1 = vivo)
        self.matriz = np.zeros((filas, columnas), dtype=int)
        
        # Eventos
        self.canvas.bind("<Button-1>", self.toggle_celda)
        self.root.after(100, self.actualizar)
    
    def toggle_pausa(self):
        self.pausa = not self.pausa
    
    def reiniciar(self):
        self.matriz = np.zeros((self.filas, self.columnas), dtype=int)
        self.dibujar_matriz()
    
    def aleatorio(self):
        self.matriz = np.random.choice([0, 1], size=(self.filas, self.columnas), p=[0.8, 0.2])
        self.dibujar_matriz()
    
    def toggle_celda(self, event):
        if self.pausa:
            col = event.x // self.cell_size
            fila = event.y // self.cell_size
            if 0 <= fila < self.filas and 0 <= col < self.columnas:
                self.matriz[fila, col] = 1 - self.matriz[fila, col]
                self.dibujar_celda(fila, col)
    
    def contar_vecinos(self, fila, col):
        total = 0
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:
                if i == 0 and j == 0:
                    continue
                f = (fila + i) % self.filas
                c = (col + j) % self.columnas
                total += self.matriz[f, c]
        return total
    
    def actualizar(self):
        if not self.pausa:
            nueva_matriz = np.zeros((self.filas, self.columnas), dtype=int)
            for fila in range(self.filas):
                for col in range(self.columnas):
                    vecinos = self.contar_vecinos(fila, col)
                    if self.matriz[fila, col] == 1:
                        if vecinos in [2, 3]:
                            nueva_matriz[fila, col] = 1
                    else:
                        if vecinos == 3:
                            nueva_matriz[fila, col] = 1
            self.matriz = nueva_matriz
            self.dibujar_matriz()
        
        self.root.after(200, self.actualizar)
    
    def dibujar_celda(self, fila, col):
        x1 = col * self.cell_size
        y1 = fila * self.cell_size
        x2 = x1 + self.cell_size
        y2 = y1 + self.cell_size
        
        if self.matriz[fila, col] == 1:
            self.canvas.create_rectangle(x1, y1, x2, y2, fill='black', outline='gray')
        else:
            self.canvas.create_rectangle(x1, y1, x2, y2, fill='white', outline='gray')
    
    def dibujar_matriz(self):
        self.canvas.delete("all")
        for fila in range(self.filas):
            for col in range(self.columnas):
                self.dibujar_celda(fila, col)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Juego de la Vida de Conway")
    juego = JuegoDeLaVida(root)
    root.mainloop()