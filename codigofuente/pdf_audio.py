from PyPDF2 import PdfReader
import pyttsx3, pypdf2

Entrada = open("Bienvenido.pdf", "rb")

lector = PdfReader(Entrada)

Habla = pyttsx3.init()

for pagina in lector.pages:
    Texto = pagina.extract_text()
    if Texto:
        Habla.say(Texto)
        Habla.runAndWait()

Habla.stop()