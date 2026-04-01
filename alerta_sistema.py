# Módulo: alerta_sistema.py

def enviar_notificacion(estado):
    if "ALERTA" in estado:
        print("📧 ENVIANDO CORREO AL JEFE: Se ha detectado una falla de integridad.")
    else:
        print("🌟 DASHBOARD: Todo está en verde. Seguimos certificados.")