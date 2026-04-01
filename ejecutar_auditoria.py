import os
import sys
import motor_integridad
import analista_ia
import generador_pdf
import pandas as pd
from datetime import datetime

# Configuración de entrada
RUC_CLIENTE = sys.argv[1] if len(sys.argv) > 1 else "20556866377"
FECHA_CONTRATO = sys.argv[2] if len(sys.argv) > 2 else "2025-11-25"

CARPETA_REPORTES = "REPORTES_HISTORICOS"
if not os.path.exists(CARPETA_REPORTES):
    os.makedirs(CARPETA_REPORTES)

print(f"--- ANALIZANDO PARA RUC: {RUC_CLIENTE} ---")

# Listar PDFs ignorando los reportes ya generados
archivos = [f for f in os.listdir('.') if f.endswith('.pdf') and "Informe_Certificacion" not in f]
datos_informe = []

for doc in archivos:
    print(f"Procesando: {doc}")
    res_integ = motor_integridad.revisar_archivo(doc, FECHA_CONTRATO)
    texto_pdf = analista_ia.leer_pdf_real(doc)
    res_cont = analista_ia.validar_ruc(texto_pdf, RUC_CLIENTE)
    
    datos_informe.append({
        "Archivo": doc,
        "Integridad": res_integ,
        "Legal": res_cont
    })

# Nombres de archivos de salida
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
nombre_base = f"Reporte_{RUC_CLIENTE}_{timestamp}"

# 1. Guardar CSV (Excel)
df = pd.DataFrame(datos_informe)
df.to_csv("ultimo_reporte.csv", index=False, sep=';', encoding='utf-8-sig')
df.to_csv(os.path.join(CARPETA_REPORTES, f"{nombre_base}.csv"), index=False, sep=';', encoding='utf-8-sig')

# 2. Guardar PDF Profesional
nombre_pdf_principal = f"Informe_Certificacion_{RUC_CLIENTE}.pdf"
generador_pdf.crear_reporte_pdf(datos_informe, RUC_CLIENTE, nombre_pdf_principal)
# Copia al histórico
generador_pdf.crear_reporte_pdf(datos_informe, RUC_CLIENTE, os.path.join(CARPETA_REPORTES, f"{nombre_base}.pdf"))

print("--- PROCESO FINALIZADO CON EXITO ---")