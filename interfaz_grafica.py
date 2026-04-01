import customtkinter as ctk
import subprocess
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ICOCert 360 - Panel Gerencial")
        self.geometry("600x650")

        self.label = ctk.CTkLabel(self, text="SISTEMA DE AUDITORIA MONTAÑEZ", font=("Roboto", 24, "bold"))
        self.label.pack(pady=20)

        # Entradas
        self.label_ruc = ctk.CTkLabel(self, text="RUC de la Empresa:")
        self.label_ruc.pack()
        self.entry_ruc = ctk.CTkEntry(self, width=300)
        self.entry_ruc.insert(0, "20556866377")
        self.entry_ruc.pack(pady=5)

        self.label_fecha = ctk.CTkLabel(self, text="Fecha Limite (AAAA-MM-DD):")
        self.label_fecha.pack()
        self.entry_fecha = ctk.CTkEntry(self, width=300)
        self.entry_fecha.insert(0, "2025-11-25")
        self.entry_fecha.pack(pady=5)

        # Botones
        self.btn_run = ctk.CTkButton(self, text="INICIAR AUDITORIA", command=self.ejecutar_proceso, fg_color="#1f538d", height=40)
        self.btn_run.pack(pady=20)

        self.btn_excel = ctk.CTkButton(self, text="ABRIR EXCEL", command=self.abrir_excel, fg_color="#2d8c3c")
        self.btn_excel.pack(pady=5)

        self.btn_pdf = ctk.CTkButton(self, text="ABRIR INFORME PDF", command=self.abrir_pdf, fg_color="#d32f2f")
        self.btn_pdf.pack(pady=5)

        self.textbox = ctk.CTkTextbox(self, width=500, height=200)
        self.textbox.pack(pady=20)

    def ejecutar_proceso(self):
        try:
            self.textbox.delete("0.0", "end")
            self.textbox.insert("insert", "Procesando... Espere un momento.\n")
            self.update()
            
            cmd = f'python ejecutar_auditoria.py {self.entry_ruc.get()} {self.entry_fecha.get()}'
            resultado = subprocess.check_output(cmd, stderr=subprocess.STDOUT, shell=True).decode("latin-1")
            
            self.textbox.insert("insert", resultado)
        except Exception as e:
            self.textbox.insert("insert", f"\n[ERROR]: {str(e)}\nVerifique que ningun archivo este abierto en Excel o PDF.")

    def abrir_excel(self):
        if os.path.exists("ultimo_reporte.csv"):
            os.startfile("ultimo_reporte.csv")

    def abrir_pdf(self):
        nombre = f"Informe_Certificacion_{self.entry_ruc.get()}.pdf"
        if os.path.exists(nombre):
            os.startfile(nombre)

if __name__ == "__main__":
    app = App()
    app.mainloop()