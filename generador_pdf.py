from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def crear_reporte_pdf(datos, ruc_cliente, nombre_salida):
    try:
        doc = SimpleDocTemplate(nombre_salida, pagesize=letter)
        elementos = []
        estilos = getSampleStyleSheet()

        # Titulo Membrete
        titulo = Paragraph(f"<b>ICOCert 360 - REPORTE TECNICO DE AUDITORIA</b>", estilos['Title'])
        subt = Paragraph(f"RUC Auditado: {ruc_cliente} | Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')}", estilos['Normal'])
        elementos.append(titulo)
        elementos.append(subt)
        elementos.append(Spacer(1, 20))

        # Tabla
        tabla_datos = [["Archivo PDF", "Estado de Integridad", "Verificacion RUC"]]
        for d in datos:
            tabla_datos.append([d['Archivo'], d['Integridad'], d['Legal']])

        t = Table(tabla_datos, colWidths=[220, 160, 100])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ]))
        elementos.append(t)
        
        elementos.append(Spacer(1, 30))
        elementos.append(Paragraph("<b>Nota:</b> Resultado generado por el motor ICOCert 360 v1.0.", estilos['Italic']))

        doc.build(elementos)
    except Exception as e:
        print(f"Error creando PDF: {e}")