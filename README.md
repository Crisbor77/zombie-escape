# 🧟 Zombi Escape

Juego de supervivencia 2D con vista cenital, hecho en Python + Tkinter.
Eres el último superviviente de una ciudad infestada: el jugador debe
recorrer **10 escenarios** (mapas de 10×10) esquivando zombis con
patrullaje y campo de visión, y llegar a la salida de cada nivel antes de que
lo detecten.

Proyecto académico del **Taller de Programación II**, realizado en equipo por
**Cristian** y **Esteban**.

---

## ✨ Funcionalidades

- **10 escenarios** cargados desde archivos de texto (`escenario1.txt` … `escenario10.txt`), fáciles de editar y ampliar.
- **Movimiento con flechas** del teclado sobre una cuadrícula de 10×10.
- **Zombis con patrullaje aleatorio**: se mueven en cada turno y giran su
  dirección de visión (derecha → abajo → izquierda → arriba).
- **Campo de visión** resaltado en rojo sobre el mapa; su alcance **aumenta con
  el progreso** (1 casilla en el nivel 1, 3 en el nivel 5, 5 en el nivel 9).
- **Escondites**: si el jugador se coloca sobre un escondite, los zombis no
  pueden detectarlo.
- **Francotirador** con **5 disparos por escenario**: se introduce la
  coordenada `fila,columna` y el zombi es eliminado.
- **Progresión por niveles**: al pisar la salida se carga el siguiente
  escenario; al superar el escenario 10 aparece el mensaje **¡GANASTE!**.
- **Partida guardada**: el escenario actual se registra en `contador.txt`.

## 🛠️ Tecnologías

| Tecnología | Uso |
|---|---|
| **Python 3** | Lenguaje principal (probado con 3.13) |
| **Tkinter** | Interfaz gráfica (módulo de la biblioteca estándar) |
| **Pillow** | Carga y escalado de los sprites del juego |
| **Archivos de texto** | Formato de los escenarios (matrices de 10×10) |

## 🚀 Ejecución

```bash
# 1. Clonar el repositorio
git clone <url-del-repositorio>
cd ZombieEscapeTaller2

# 2. (Opcional) Entorno virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # Linux / macOS

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar el juego (desde la raíz del proyecto)
python proyecto_zombies.py
```

> **Nota:** en Debian/Ubuntu falta el módulo `tkinter` del sistema:
> `sudo apt install python3-tk`.
> El juego lee los escenarios y las imágenes con rutas relativas, por lo que
> debe ejecutarse desde la raíz del repositorio.

### 🎮 Controles

| Acción | Control |
|---|---|
| Mover al jugador | Flechas del teclado (`↑` `↓` `←` `→`) |
| Activar el francotirador | Botón **Francotirador** |
| Disparar | Coordenadas `fila,columna` + botón **Disparar** |

### 🗺️ Formato de los escenarios

Cada escenario es un archivo `.txt` de 10 líneas con 10 caracteres:

| Carácter | Significado |
|---|---|
| `B` | Edificio (obstáculo) |
| `*` | Camino |
| `E` | Escondite (el jugador queda oculto) |
| `I` | Posición inicial del jugador |
| `s` | Salida del escenario |
| `Z` | Zombi |

Para añadir un escenario nuevo, crea `escenario11.txt` con ese formato y deja
`contador.txt` con el número del escenario en el que quieras empezar.
Más detalles en [`agregar_escenarios.txt`](agregar_escenarios.txt).

## 📂 Estructura del proyecto

```text
.
├── proyecto_zombies.py           # Código del juego (punto de entrada)
├── escenario1.txt … escenario10.txt  # Mapas de los 10 niveles
├── contador.txt                  # Escenario actual de la partida
├── agregar_escenarios.txt        # Manual para añadir escenarios
├── carretera.png                 # Sprites del juego
├── edificio.png
├── escondite.png
├── jugador.png
├── salida.png
├── zombie.png
├── docs/                         # Documentación del taller
├── requirements.txt              # Dependencias externas
└── .gitignore
```

## ✍️ Créditos

- **Autores:** Cristian y Esteban
  Proyecto realizado en equipo como entregable del Taller de Programación II.
- **Enunciado del taller:** [`docs/Proyecto II Taller - Zombie Escape.pdf`](docs/Proyecto%20II%20Taller%20-%20Zombie%20Escape.pdf)
- **Recursos gráficos:** los sprites del jugador (`jugador.png`) y del escondite
  (`escondite.png`) son ilustraciones originales creadas para este proyecto; el
  resto de los sprites se obtuvo de bancos de imágenes de uso libre. En versiones
  anteriores del repositorio estos dos recursos eran ilustraciones de terceros
  —el sprite del jugador procedía de *Getty Images / iStockphoto* (autor
  original: `the8monkey`)—: se sustituyeron por recursos propios y se retiraron
  del historial del repositorio por motivos de licencia.
