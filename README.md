# LoveApp

Al abrirse, la app:

1. Reproduce una canción de fondo automáticamente
2. Dibuja un corazón animado en pantalla
3. Dibuja un árbol que crece desde el centro
4. Escribe un mensaje personalizado carácter por carácter
5. Muestra las letras de la canción sincronizadas en tiempo real
6. Permite controlar el volumen con un slider
7. Tiene un botón para reiniciar toda la animación desde cero

## Capturas


![Imagen de la aplicación](images/app.png)

## Requisitos

- Python 3.12 (Recomendado) o superior 
- La siguiente librería:

```bash
pip install pygame
```

> `turtle` y `tkinter` vienen incluidos con Python, no necesitan instalación adicional.

## Instalacion y uso

```bash
# 1. Clona el repositorio
git clone https://github.com/toko0715/LoveSimpleApp.git
cd LoveSimpleApp

# 2. Instala las dependencias
pip install pygame

# 3. Coloca tu archivo de musica en la carpeta del proyecto
#    (debe llamarse igual que lo que pongas en AUDIO_FILE)

# 4. Ejecuta la app
python love.py
```

## Personalizacion

Todo lo que necesitas editar está en la sección **CONFIGURACION** al inicio del archivo `love.py`. No necesitas tocar nada más.

```python
# ╔══════════════════════════════════════════════════════╗
# ║                   CONFIGURACIÓN                      ║
# ╚══════════════════════════════════════════════════════╝
```

### Audio

```python
AUDIO_FILE      = "Calidez.mp3"   # nombre del archivo de musica (esa es mi fav xD)
VOLUMEN_INICIAL = 50              # volumen al arrancar (0 a 100)
```

| Variable | Descripcion | Ejemplo |
|---|---|---|
| `AUDIO_FILE` | Nombre del archivo de musica. Debe estar en la misma carpeta que `love.py`. Acepta `.wav` y `.mp3` | `"MiCancion.mp3"` |
| `VOLUMEN_INICIAL` | Volumen con el que arranca la app, de 0 (silencio) a 100 (maximo) | `75` |

### Mensaje animado

```python
MENSAJE = (
    "Aqui va tu mensaje personalizado. "
    "Puedes dividirlo en varias lineas de texto asi "
    "para que sea mas facil de editar."
)
CHARS_POR_LINEA = 55   # caracteres maximos por linea
VELOCIDAD_TEXTO = 70   # ms entre cada caracter
```

| Variable | Descripcion | Ejemplo |
|---|---|---|
| `MENSAJE` | El texto que se escribe letra por letra en pantalla | `"Hola mi amor..."` |
| `CHARS_POR_LINEA` | Cuantos caracteres caben por linea antes de hacer salto. El corte respeta palabras completas | `40` (lineas cortas) / `80` (lineas largas) |
| `VELOCIDAD_TEXTO` | Milisegundos entre cada caracter. Menor numero = escribe mas rapido | `30` (rapido) / `120` (lento) |

> Si tu mensaje tiene tildes o caracteres especiales (ñ, é, ü), asegurate de guardar el archivo con codificacion **UTF-8**.

### Velocidades de dibujo

```python
VELOCIDAD_CORAZON = 80   # ms entre cada punto del corazon
VELOCIDAD_ARBOL   = 10   # ms entre cada paso del arbol
```

| Variable | Descripcion | Ejemplo |
|---|---|---|
| `VELOCIDAD_CORAZON` | Velocidad de la animacion del corazon en milisegundos | `20` (rapido) / `150` (lento) |
| `VELOCIDAD_ARBOL` | Velocidad de la animacion del arbol en milisegundos | `1` (casi instantaneo) / `50` (visible paso a paso) |

### Letras sincronizadas

```python
LYRICS = [
    (0,    "Texto que aparece al segundo 0"),
    (5.4,  "Texto que aparece al segundo 5.4"),
    (18.3, "Texto que aparece al segundo 18.3"),
    (60,   ""),   # linea vacia al final para limpiar la pantalla
]
```

Cada línea es una tupla de **(tiempo en segundos, texto a mostrar)**.

Tips:
- Usa `\n` dentro del texto para hacer saltos de línea: `"Primera linea\nSegunda linea"`
- El texto aparece cuando la cancion llega a ese segundo exacto
- Termina siempre con una entrada `(X, "")` para que la pantalla quede limpia al final

Para obtener los tiempos de forma sencilla, el proyecto incluye el script `obtener_tiempos.py` (ver seccion mas abajo).

## Script: obtener_tiempos.py

El proyecto incluye un script auxiliar para ayudarte a sincronizar las letras sin necesidad de un editor de audio externo.

### Como usarlo

```bash
python obtener_tiempos.py
```

Al correrlo, la cancion empieza a sonar y el programa queda esperando. Cada vez que presionas **Enter**, registra el tiempo exacto en el que estas en la cancion. Al terminar, imprime en pantalla el codigo listo para copiar y pegar en la variable `LYRICS` de `love.py`.

### Ejemplo de salida

```
Presiona Enter cada vez que empiece un parrafo nuevo.
Al terminar cierra la ventana o Ctrl+C

  [1] → 4.2s
  [2] → 9.8s
  [3] → 15.1s

--- Copia esto en tu script principal ---
lyrics = [
    (0, ""),  # agrega el texto de cada parrafo
    (4.2, "parrafo 1"),
    (9.8, "parrafo 2"),
    (15.1, "parrafo 3"),
]
```

### Flujo recomendado

1. Corre `obtener_tiempos.py` y presiona Enter al inicio de cada verso o parrafo
2. Copia el bloque `lyrics = [...]` que imprime al final
3. Pegalo en `love.py` como valor de `LYRICS`
4. Rellena el texto de cada parrafo entre las comillas
5. Corre `love.py` y ajusta los tiempos a mano si alguno quedo desfasado

## Estructura del proyecto

```
tu-repo/
│
├── love.py                 # Codigo principal
├── obtener_tiempos.py      # Script auxiliar para sincronizar letras
├── Calidez.mp3             # Tu archivo de musica (debes agregarlo tu)
├── icono.ico               # Icono del app (puedes cambiarlo)
├── README.md               # Este archivo
└── images/                 # Carpeta opcional para capturas
    └── app.png
```

> El proyecto incluye un audio de ejemplo (Calidez.mp3). Puedes reemplazarlo por cualquier otro archivo de audio.

## Generar un ejecutable (.exe)

Si quieres compartir la app sin que la otra persona necesite instalar Python:

```bash
# 1. Instala PyInstaller
pip install pyinstaller

# 2. Genera el ejecutable (reemplaza Calidez.mp3 con tu archivo)
pyinstaller --onedir --windowed --add-data "Calidez.mp3;." --icon="icono.ico" love.py

# 3. La carpeta con todo lo necesario estara en dist/love/
```

> Para compartirlo, comprime la carpeta `dist/love/` en un `.zip` y enviala. La otra persona solo tiene que descomprimirla y ejecutar `love.exe`.

## Problemas comunes

**La musica no suena:**
- Verifica que el archivo de audio este en la misma carpeta que `love.py`
- Confirma que el nombre en `AUDIO_FILE` coincide exactamente (incluyendo mayusculas y extension)

**La ventana se abre y se cierra sola:**
- Ejecuta desde la terminal con `python love.py` para ver el mensaje de error completo

**El texto se ve cortado en pantalla:**
- Reduce `CHARS_POR_LINEA` a un numero menor (ej: `40`)

**Las letras no sincronizan bien:**
- Vuelve a correr `obtener_tiempos.py` o ajusta los valores de `LYRICS` manualmente

**No se pudo ejecutar el comando para generar el ejecutable:**
- Intente ejecutarlo en una terminal del sistema (PowerShell o CMD) en lugar de la terminal de Visual Studio Code.
## Creditos

Hecho por Jheremy Delgado 2026