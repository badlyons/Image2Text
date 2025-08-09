## Instrucciones de inicialización

### 1️⃣ Crear el entorno virtual `.venv` en Git Bash

```bash
python -m venv .venv
````

### 2️⃣ Activar el entorno virtual `.venv` en Git Bash

```bash
source .venv/Scripts/activate
```

### 3️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```


### 📦 Instalación de Tesseract

Repositorio oficial:
🔗 [https://github.com/tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract)

Una vez descargado e instalado, recuerda **agregar la ruta de instalación al PATH de Windows**.
La ruta exacta dependerá de dónde hayas instalado Tesseract.

Ejemplo de rutas comunes en Windows:

```
C:\Program Files\Tesseract-OCR
```

o

```
C:\Archivos de programa\Tesseract-OCR
```


![alt text](images/image.png)

![alt text](images/image-1.png)

![alt text](images/image-2.png)

![alt text](images/image-3.png)


## Uso

El programa reconoce texto en imágenes tanto en inglés como en español.
Al ejecutarlo, se mantiene en segundo plano mientras la terminal permanezca abierta.

**Funcionamiento:**
1. Una vez iniciado, el programa espera que se copie una imagen al portapapeles de Windows.
2. Al detectar una imagen, extrae automáticamente su texto y lo guarda en el archivo output.txt.
3. El programa continúa en ejecución, esperando nuevas imágenes. Cada vez que se copie una imagen al portapapeles, el contenido del archivo output.txt se actualizará automáticamente con el nuevo texto extraído.


>Para detener el programa, basta con presionar Ctrl + C en la terminal en la que fue lanzado.