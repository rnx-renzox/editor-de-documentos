import PyPDF2

def leer_pdf_real(nombre_archivo):
    try:
        with open(nombre_archivo, 'rb') as archivo:
            lector = PyPDF2.PdfReader(archivo)
            texto_completo = ""
            for pagina in lector.pages:
                texto_completo += pagina.extract_text()
            return texto_completo
    except:
        return ""

def validar_ruc(texto, ruc_esperado):
    if ruc_esperado in texto:
        return "OK: RUC Validado"
    else:
        return "ERROR: RUC no encontrado"