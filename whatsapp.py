import pandas as pd
import pywhatkit as kit
import time

# Cargar los números desde el archivo Excel
ruta_archivo = "BD_Luisa.xlsx"
hoja = "Hoja2"
df = pd.read_excel(ruta_archivo, sheet_name=hoja)

# Asegúrate de que la columna se llama exactamente "Numero"
numeros = df["Numero"].dropna().astype(str).tolist()

# Mensaje a enviar
mensaje = (
    "A continuación, te compartimos información importante para tu participación en el evento:\n\n"
    "🗓 *Fecha:* Jueves 19 de junio, de 7:30 a. m. a 1:00 p. m.\n"
    "⏰ *Hora de registro:* A partir de las 7:30 a. m. (importante para validar datos y demás).\n"
    "📍 *Lugar:* Universidad EAFIT – sede Medellín - Bloque 19 – Hall 4.º piso:\n"
    "https://www.eafit.edu.co/campus-eafit/mapa\n\n"
    "*Ingreso peatonal y vehicular:* https://www.eafit.edu.co/reglamento-ingreso-peatonal-vehicular#230548828-3725221582\n"
    "Te recomendamos llegar temprano para facilitar el proceso de ingreso y registro.\n"
    "En la Universidad rige el pico y placa, como en la ciudad.\n"
    "Es necesario portar el documento de identidad.\n\n"
    "🎁 El evento incluye souvenir y refrigerio.\n"
    "📜 Al finalizar, recibirás insignia y certificado de participación.\n\n"
    "📌 Por favor, responde a este mensaje para confirmar la lectura.\n"
    "¡Nos vemos mañana! 😊"
)

# Enviar mensaje a cada número
for numero in numeros:
    if not numero.startswith("+"):
        numero = "+57" + numero  # Asume Colombia
    print(f"Enviando a {numero}")
    try:
        kit.sendwhatmsg_instantly(
            phone_no=numero,
            message=mensaje,
            wait_time=10,
            tab_close=True
        )
        time.sleep(10)  # espera entre envíos
    except Exception as e:
        print(f"Error con {numero}: {e}")
