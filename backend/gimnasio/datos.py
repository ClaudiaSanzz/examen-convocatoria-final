"""Lectura, limpieza y codificacion de los datos de socios.

Las mismas funciones se usan al ENTRENAR (sobre el CSV) y al PREDECIR (sobre
una fila que llega a la API): asi el modelo siempre recibe los datos
preparados de la misma forma.
"""
import pandas as pd

OBJETIVO = "baja"
COLUMNAS_OBLIGATORIAS = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
    OBJETIVO,
]
COLUMNAS_CON_NULOS = ["visitas_mes", "cuota_mensual"]
PLANES = {"basico": 0, "estandar": 1, "premium": 2}
SI_NO = {"no": 0, "si": 1}
# Orden exacto de columnas que recibe el modelo
VARIABLES = [
    "edad",
    "meses_antiguedad",
    "visitas_mes",
    "plan",
    "cuota_mensual",
    "entrenador_personal",
    "quejas_ultimo_anio",
]


def cargar_datos(ruta) -> pd.DataFrame:
    # TODO B1
    datos = pd.read_csv(ruta)

    for columna in COLUMNAS_OBLIGATORIAS: 
        if columna not in datos.columns:
            raise ValueError(f"falta la columna {columna}")

    return datos 


def normalizar_texto(valor) -> str:
    # TODO B2
    return valor.strip().lower()


def limpiar(datos: pd.DataFrame) -> pd.DataFrame:
    # TODO B2
    datos = datos.copy()
    datos = datos.dropna(subset=[OBJETIVO])

    for columna in COLUMNAS_CON_NULOS:
        mediana=datos[columna].median()
        datos[columna]=datos[columna].fillna(mediana)

    datos["plan"]=datos["plan"].apply(normalizar_texto)

    datos["entrenador_personal"] = datos["entrenador_personal"].apply(normalizar_texto)
    return datos

def codificar(datos: pd.DataFrame) -> pd.DataFrame:
    codificado = datos.copy()
    codificado["plan"] = codificado["plan"].replace(PLANES).astype(int)
    # TODO B3
    codificado["entrenador_personal"] = codificado["entrenador_personal"].replace(SI_NO).astype(int)

    return codificado[VARIABLES]
    
