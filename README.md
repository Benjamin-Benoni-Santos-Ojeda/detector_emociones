# Detector de Emociones

Un programa que dice si un texto es positivo, negativo o neutral.

## ¿Qué es?

Lee un texto o canción y te dice:
- **POSITIVO** = Texto feliz 
- **NEGATIVO** = Texto triste 
- **NEUTRAL** = Texto normal 

## ¿Cómo lo uso?

### Paso 1: Ejecutar el programa

```bash
python run.py
```

### Paso 2: Escribir o pegar texto

Escribe algo en la caja de texto. Puede ser:
- Una oración
- Una canción
- Un párrafo
- Lo que quieras

### Paso 3: Hacer clic en "Analizar"

El programa te mostrará:
- Si es positivo, negativo o neutral
- Un número de confianza (0-99%)

## Ejemplos

**"Estoy muy feliz"** → POSITIVO ✓

**"Me siento triste"** → NEGATIVO ✗

**"No no estoy feliz"** → NEGATIVO ✗

**"Esto está bien chido"** → POSITIVO ✓ (mexicano)

## ¿Qué necesito?

- Python 3.8 o mayor
- Nada más (tkinter viene incluido)

## ¿Cómo agrego más palabras?

Abre `src/Ventana.py` y edita estas listas al inicio:

```python
PALABRAS_POSITIVAS = {
    "feliz", "excelente", "adorable", ...
    # Agrega aquí tus palabras positivas
}

PALABRAS_NEGATIVAS = {
    "triste", "horrible", "malo", ...
    # Agrega aquí tus palabras negativas
}
```

Luego reinicia el programa.

## Estructura

```
detector_emociones/
├── run.py              ← Ejecuta esto
├── src/
│   └── Ventana.py      ← Aquí está todo
├── README.md           ← Este archivo
└── requeriments.txt    ← Dependencias (vacío)
```

## ¿Cómo se hizo?

### Paso 1: Crear la carpeta del proyecto
```bash
mkdir detector_emociones
cd detector_emociones
```

### Paso 2: Crear la estructura
```bash
mkdir src
mkdir data
```

### Paso 3: Crear el archivo principal (Ventana.py)
En `src/Ventana.py` agregamos:
- Una clase `AnalizadorEmociones` que lee el texto
- Listas de palabras positivas y negativas (382 + 257 palabras)
- Una clase `VentanaEmociones` que crea la interfaz gráfica
- Botones para "Analizar" y "Limpiar"

### Paso 4: Crear el archivo para ejecutar (run.py)
En `run.py` simplemente:
```python
from src.Ventana import VentanaEmociones

app = VentanaEmociones()
app.ejecutar()
```

### Paso 5: Crear el archivo de dependencias
En `requeriments.txt`:
```
tkinter
```

(tkinter viene incluido en Python, así que no necesitas instalar nada)

### Paso 6: Listo
¡Ya está! Ahora solo ejecuta `python run.py`

## Eso es todo

¡Listo! Solo ejecuta `python run.py` y úsalo.
