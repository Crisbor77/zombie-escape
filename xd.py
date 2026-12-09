from tkinter import Tk, Canvas, messagebox, Label, Entry, Button
from PIL import Image, ImageTk
import random
import os
# Ventana
ventana = Tk()
ventana.title("Juego de Zombies")
ventana.geometry("800x600")
ventana.resizable(False, False)
canvas = Canvas(ventana, width=800, height=600)
canvas.pack()
import os
print("Archivos en la carpeta:", os.listdir())
print("¿Existe escondite.png?:", os.path.isfile("escondite.png"))
# Cargar imágenes según el carácter
def cargar_imagenes():
    global img_edificio, img_zombie, img_escondite, img_carretera, img_jugador, img_salida
    img_edificio = ImageTk.PhotoImage(Image.open("edificio.png").resize((30, 30)))
    img_zombie = ImageTk.PhotoImage(Image.open("zombie.png").resize((30, 30)))
    img_escondite = ImageTk.PhotoImage(Image.open("escondite.png").resize((30, 30)))
    img_carretera = ImageTk.PhotoImage(Image.open("carretera.png").resize((30, 30)))
    img_jugador = ImageTk.PhotoImage(Image.open("jugador.png").resize((30, 30)))
    img_salida = ImageTk.PhotoImage(Image.open("salida.png").resize((30, 30)))

cargar_imagenes()

# Variable global para la dirección de visión del zombie
direcciones_vision = [("Derecha", (0, 1)), ("Abajo", (1, 0)), ("Izquierda", (0, -1)), ("Arriba", (-1, 0))]
indice_vision = 0  # Comienza mirando a la derecha

# Label para mostrar el rango de visión y dirección
#RANGO_VISION = 3
label_vision = Label(ventana, text="", font=("Arial", 14))
label_vision.place(x=10, y=400)

# Francotirador: 5 tiros por mapa
TIROS_MAX = 5
tiros_restantes = TIROS_MAX

def obtener_rango_vision():
    with open('contador.txt', 'r') as contador_file:
        contador = int(contador_file.read())
    return 1 + ((contador - 1) // 2)


def activar_francotirador():
    global tiros_restantes
    if tiros_restantes <= 0:
        messagebox.showinfo("Francotirador", "¡ Ya usaste todos los tiros en este mapa :( !")
        return
    entry_coords.config(state="normal")
    btn_disparar.config(state="normal")
    btn_francotirador.config(state="disabled")

def disparar_francotirador():
    global tiros_restantes
    coords = entry_coords.get().replace(" ", "").split(",")
    if len(coords) != 2 or not coords[0].isdigit() or not coords[1].isdigit():
        messagebox.showerror("Error", "Introduce coordenadas válidas: fila,columna")
        return
    y, x = int(coords[0]), int(coords[1])
    if 0 <= y < len(mapa) and 0 <= x < len(mapa[0]):
        if mapa[y][x] == 'Z':
            mapa[y][x] = '*'
            messagebox.showinfo("Francotirador", "¡Zombie eliminado!")
            dibujar_mapa(mapa)
        else:
            messagebox.showinfo("Francotirador", "No hay zombie en esas coordenadas.")
        tiros_restantes -= 1
        label_tiros.config(text=f"Tiros restantes: {tiros_restantes}")
        entry_coords.delete(0, "end")
        entry_coords.config(state="disabled")
        btn_disparar.config(state="disabled")
        btn_francotirador.config(state="normal" if tiros_restantes > 0 else "disabled")
    else:
        messagebox.showerror("Error", "Coordenadas fuera del mapa.")

def reiniciar_francotirador():
    global tiros_restantes
    tiros_restantes = TIROS_MAX
    entry_coords.delete(0, "end")
    entry_coords.config(state="disabled")
    btn_disparar.config(state="disabled")
    btn_francotirador.config(state="normal")
    label_tiros.config(text=f"Tiros restantes: {tiros_restantes}")

# Widgets para francotirador
btn_francotirador = Button(ventana, text="Francotirador", command=activar_francotirador)
btn_francotirador.place(x=10, y=440)
entry_coords = Entry(ventana, state="disabled", width=10)
entry_coords.place(x=130, y=445)
btn_disparar = Button(ventana, text="Disparar", command=disparar_francotirador, state="disabled")
btn_disparar.place(x=220, y=440)
label_tiros = Label(ventana, text=f"Tiros restantes: {TIROS_MAX}", font=("Arial", 12))
label_tiros.place(x=320, y=440)

caracter_debajo = " "

def contador():
    with open('contador.txt', 'r+') as contador_file:
        contador = int(contador_file.read())
        contador += 1
        contador_file.seek(0)
        contador_file.write(str(contador))
        contador_file.truncate()

def inicializar_caracter_debajo():
    global caracter_debajo
    for y, fila in enumerate(mapa):
        for x, celda in enumerate(fila):
            if celda == 'I':
                caracter_debajo = " "
                return

def leer_mapa():
    with open('contador.txt', 'r') as contador_file:
        contador = int(contador_file.read())
    nombre_mapa = f"escenario{contador}.txt"
    with open(nombre_mapa, "r", encoding="utf-8") as archivo:
        mapa = [list(linea.rstrip('\n')) for linea in archivo.readlines()]
    return mapa

def campo_vision_zombie_direccion(mapa, zy, zx, direccion):
    vision = set()
    nombre_dir, (dy, dx) = direccion
    rango = obtener_rango_vision()
    for i in range(1, rango+1):
        ny, nx = zy + dy*i, zx + dx*i
        if not (0 <= ny < len(mapa) and 0 <= nx < len(mapa[0])):
            break
        if mapa[ny][nx] in ('B', 'E'):
            break
        vision.add((ny, nx))
    return vision
def actualizar_label_vision(nombre_dir):
    label_vision.config(
        text=f"El zombie puede verte a {obtener_rango_vision()} casillas y está viendo a {nombre_dir}"
    )

def dibujar_mapa(mapa):
    canvas.delete("all")
    campo = 30
    for y, fila in enumerate(mapa):
        for x, celda in enumerate(fila):
            if celda == 'B':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_edificio)
            elif celda == 'Z':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_zombie)
            elif celda == 'E':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_escondite)
            elif celda == '*':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_carretera)
            elif celda == 'I':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_jugador)
            elif celda == 's':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_salida)
            elif celda == ' ':
                canvas.create_image(x * campo + campo // 2, y * campo + campo // 2, image=img_carretera)
                
            else:
                canvas.create_text(
                    x * campo + campo // 2,
                    y * campo + campo // 2,
                    text=celda,
                    font=("Courier", campo - 8),
                    fill="black"
                )
    # Dibuja el campo de visión del zombie (solo el primero que encuentre)
    for y in range(len(mapa)):
        for x in range(len(mapa[0])):
            if mapa[y][x] == 'Z':
                nombre_dir, _ = direcciones_vision[indice_vision]
                vision = campo_vision_zombie_direccion(mapa, y, x, direcciones_vision[indice_vision])
                for vy, vx in vision:
                    canvas.create_rectangle(
                        vx * campo, vy * campo,
                        vx * campo + campo, vy * campo + campo,
                        outline="red", width=2
                    )
                actualizar_label_vision(nombre_dir)
                #return  # Solo muestra el campo de visión del primer zombie

def jugador_en_vision():
    for y in range(len(mapa)):
        for x in range(len(mapa[0])):
            if mapa[y][x] == 'Z':
                vision = campo_vision_zombie_direccion(mapa, y, x, direcciones_vision[indice_vision])
                for vy, vx in vision:
                    if mapa[vy][vx] == 'I':
                        if caracter_debajo != 'E':
                            return True
    return False




def mover_jugador(event):
    global mapa, caracter_debajo, indice_vision

    for y, fila in enumerate(mapa):
        for x, celda in enumerate(fila):
            if celda == 'I':
                pos_x, pos_y = x, y
                break

    nueva_x, nueva_y = pos_x, pos_y

    if event.keysym == "Up" and pos_y > 0:
        nueva_y = pos_y - 1
    elif event.keysym == "Down" and pos_y < len(mapa) - 1:
        nueva_y = pos_y + 1
    elif event.keysym == "Left" and pos_x > 0:
        nueva_x = pos_x - 1
    elif event.keysym == "Right" and pos_x < len(mapa[0]) - 1:
        nueva_x = pos_x + 1

    destino = mapa[nueva_y][nueva_x]

    if destino != 'B':
        if destino == 's':
            # --- INICIO CAMBIO ---
            with open('contador.txt', 'r+') as contador_file:
                contador = int(contador_file.read())
                contador += 1
                nombre_mapa = f"escenario{contador}.txt"
                if not os.path.isfile(nombre_mapa):
                    # No hay más mapas, mostrar mensaje de victoria
                    win_label = Label(ventana, text="¡GANASTE!", font=("Arial Black", 48), fg="green", bg="white")
                    win_label.place(relx=0.5, rely=0.5, anchor="center")
                    ventana.after(3000, ventana.destroy)  # Cierra la ventana después de 3 segundos
                    return
                contador_file.seek(0)
                contador_file.write(str(contador))
                contador_file.truncate()
            # --- FIN CAMBIO ---
            mapa = leer_mapa()
            inicializar_caracter_debajo()
            reiniciar_francotirador()
            dibujar_mapa(mapa)
            return
        mapa[pos_y][pos_x] = caracter_debajo
        caracter_debajo = destino
        mapa[nueva_y][nueva_x] = 'I'

    indice_vision = (indice_vision + 1) % 4

    mover_zombies()
    dibujar_mapa(mapa)

    if jugador_en_vision():
        messagebox.showinfo("¡Perdiste!", "¡Un zombie te ha visto!")
        ventana.quit()

caracteres_debajo_zombies = {}

def mover_zombies():
    global caracteres_debajo_zombies
    nuevas_posiciones = []
    ya_ocupado = set()
    nuevos_caracteres_debajo = {}

    for y in range(len(mapa)):
        for x in range(len(mapa[0])):
            if mapa[y][x] == 'Z':
                direcciones = [(0, 1), (1, 0), (0, -1), (-1, 0)]
                random.shuffle(direcciones)
                for dy, dx in direcciones:
                    ny, nx = y + dy, x + dx
                    if (0 <= ny < len(mapa) and 0 <= nx < len(mapa[0]) and
                        mapa[ny][nx] not in ('B', 'Z', 'I', 's') and (ny, nx) not in ya_ocupado):
                        nuevas_posiciones.append((y, x, ny, nx))
                        ya_ocupado.add((ny, nx))
                        break

    for y, x, ny, nx in nuevas_posiciones:
        debajo = caracteres_debajo_zombies.get((y, x), ' ')
        mapa[y][x] = debajo
        nuevos_caracteres_debajo[(ny, nx)] = mapa[ny][nx]
        mapa[ny][nx] = 'Z'

    caracteres_debajo_zombies = nuevos_caracteres_debajo

mapa = leer_mapa()
inicializar_caracter_debajo()
dibujar_mapa(mapa)

ventana.bind("<Up>", mover_jugador)
ventana.bind("<Down>", mover_jugador)
ventana.bind("<Left>", mover_jugador)
ventana.bind("<Right>", mover_jugador)

ventana.mainloop()