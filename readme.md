# whatsapp-mensajes-evento

Script en Python para **enviar mensajes masivos de WhatsApp** a partir de una base de datos en Excel.  
Se utiliza la librería [pywhatkit](https://pypi.org/project/pywhatkit/) para automatizar el envío de mensajes.

---

## 📂 Estructura del proyecto

```
WhatsApp_Lu/
├── BD.xlsx                  # Base de datos de números
├── PyWhatKit_DB.txt         # Log interno de pywhatkit
├── whatsapp.py              # Script principal
├── readme.md                # (README original)
```

---

## ⚙️ Requisitos

- Python 3.8+
- Librerías necesarias:
  - pandas
  - pywhatkit
  - openpyxl

Instalación:
```bash
pip install pandas pywhatkit openpyxl
```

---

## 🚀 Uso

1. Prepara tu archivo Excel (ejemplo `BD.xlsx`) con una hoja que contenga la columna:
   - **Numero** → debe contener los números de WhatsApp en formato internacional (`+57...`).

2. Configura en `whatsapp.py`:
   ```python
   ruta_archivo = "BD.xlsx"     # Nombre del archivo
   hoja = "Hoja2"               # Nombre de la hoja
   ```

3. Define el mensaje que quieres enviar editando la variable:
   ```python
   mensaje = (
       "Texto personalizado con fecha, lugar y demás detalles del evento..."
   )
   ```

4. Ejecuta el script:
   ```bash
   python whatsapp.py
   ```

5. El script abrirá WhatsApp Web en tu navegador y enviará automáticamente el mensaje a cada número.

---

## ⚠️ Notas importantes

- Es necesario tener **WhatsApp Web** vinculado con tu cuenta antes de ejecutar el script.
- pywhatkit envía los mensajes con un **pequeño retardo** para no ser bloqueado por WhatsApp.
- Asegúrate de que los números estén en formato internacional (`+57...` en Colombia, etc.).
- El log de envíos se guarda en `PyWhatKit_DB.txt`.

---

## 📜 Licencia

Uso personal e interno para gestión de eventos. Ajusta la licencia según tus políticas.

---

*Generado automáticamente el 2025-08-30*
