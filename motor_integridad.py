import os
import datetime

def revisar_archivo(nombre_archivo, fecha_limite_contrato):
    try:
        segundos = os.path.getctime(nombre_archivo)
        fecha_real = datetime.datetime.fromtimestamp(segundos)
        fecha_limite = datetime.datetime.strptime(fecha_limite_contrato, "%Y-%m-%d")

        if fecha_real > fecha_limite + datetime.timedelta(days=1):
            return "ALERTA: Documento con fecha sospechosa"
        else:
            return "OK: Fecha integra"
    except:
        return "ERROR: Archivo no encontrado"