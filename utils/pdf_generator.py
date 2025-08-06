import pdfkit
import os

path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

def generar_certificado(nombre: str, curso: str, fecha: str):
    if not os.path.exists("certificados"):
        os.makedirs("certificados")

    contenido_html = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial, sans-serif; text-align: center; padding: 50px; }}
            h1 {{ color: #2c3e50; }}
        </style>
    </head>
    <body>
        <h1>Certificado de Participación</h1>
        <p>Se certifica que <strong>{nombre}</strong> ha completado satisfactoriamente el curso <strong>{curso}</strong> el día <strong>{fecha}</strong>.</p>
    </body>
    </html>
    """
    ruta_archivo = f"certificados/{nombre.replace(' ', '_')}.pdf"
    pdfkit.from_string(contenido_html, ruta_archivo, configuration=config)
    return ruta_archivo
