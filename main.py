from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from utils.pdf_generator import generar_certificado

app = FastAPI()

class CertificadoInput(BaseModel):
    nombre: str
    curso: str
    fecha: str

@app.post("/generar-certificado")
def generar(data: CertificadoInput):
    try:
        ruta = generar_certificado(data.nombre, data.curso, data.fecha)
        return {"mensaje": "Certificado generado exitosamente", "archivo": ruta}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
