from fastapi import FastAPI,HTTPException
import pandas as pd, os
app=FastAPI()
ruta=os.path.join(os.path.dirname(__file__),"marcas_vinos.xlsx")
df=pd.read_excel(ruta)
@app.get("/")
def home():
    return {"mensaje":"API de marcas funcionando correctamente"}
@app.get("/marcas")
def marcas(marca:int):
    res=df[df["Numero Marca"]==marca]
    if res.empty: raise HTTPException(status_code=404,detail="Marca no encontrada")
    nombre=res.iloc[0]["Marca"]
    msg=f"🍷 {nombre}\n\n"
    for _,row in res.iterrows():
        msg+=f"• {row['Producto']}\n  Tipo: {row['Tipo']}\n  Presentación: {row['Presentación']}\n  Precio: {row['Precio']}\n  {row['Descripción']}\n\n"
    return {"mensaje":msg}
