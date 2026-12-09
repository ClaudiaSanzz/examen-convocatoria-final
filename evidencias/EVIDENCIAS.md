# Evidencias del despliegue

Pega debajo de cada apartado la salida **real** de tu terminal (Git Bash).

## 1. Contenedores en marcha

```bash
docker compose ps
```

```
claud@MoonLatte MINGW64 C:/Users/claud/Desktop/Universidad/Máster IAA/Operacion de modelos/examen-gimnasio/examen-gimnasio/examen-convocatoria-final (main)
$ docker compose ps
NAME                                   IMAGE                                                                     COMMAND                  SERVICE    CREATED          STATUS                  PORTS
examen-convocatoria-final-backend-1    sha256:5f1057b36daa4f3d4d28f252655970dc1976fbe9f0a5ad5f2bcc38b40d4398e9   "uv run --no-dev uvi…"   backend    17 minutes ago   Up 1 second             0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
examen-convocatoria-final-frontend-1   sha256:41a74f8147317c049c97d1f2e21286d6788ecfd900ed009c49115fbd92f18673   "uv run --no-dev str…"   frontend   17 minutes ago   Up Less than a second   0.0.0.0:8501->8501/tcp, [::]:8501->8501/tcp
(gimnasio) 
claud@MoonLatte MINGW64 C:/Users/claud/Desktop/Universidad/Máster IAA/Operacion de modelos/examen-gimnasio/examen-gimnasio/examen-convocatoria-final (main)
$ 
```

## 2. Backend vivo

```bash
curl -s http://localhost:8000/health
```

```
claud@MoonLatte MINGW64 C:/Users/claud/Desktop/Universidad/Máster IAA/Operacion de modelos/examen-gimnasio/examen-gimnasio/examen-convocatoria-final (main)
$ curl -s http://localhost:8000/health
{"status":"ok"}
```

## 3. Predicción desde otra terminal, con la clave

```bash
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -H "X-API-Key: <TU_CLAVE>" \
  -d '{"edad": 35, "meses_antiguedad": 12, "visitas_mes": 6, "plan": "estandar", "cuota_mensual": 42.0, "entrenador_personal": "no", "quejas_ultimo_anio": 0}'
```

```
claud@MoonLatte MINGW64 C:/Users/claud/Desktop/Universidad/Máster IAA/Operacion de modelos/examen-gimnasio/examen-gimnasio/examen-convocatoria-final (main)
$ curl -s -X POST http://localhost:8000/predict   -H "Content-Type: application/json"   -H "X-API-Key: gimnasio123"   -d '{"edad": 35, "meses_antiguedad": 12, "visitas_mes": 6, "plan": "estandar", "cuota_mensual": 42.0, "entrenador_personal": "no", "quejas_ultimo_anio": 0}'
{"probabilidad_baja":0.6054,"riesgo":"alto","version_modelo":"1.0.0"}
```

## 4. La misma petición sin clave

```bash
curl -s -i -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"edad": 35}'
```

```
claud@MoonLatte MINGW64 C:/Users/claud/Desktop/Universidad/Máster IAA/Operacion de modelos/examen-gimnasio/examen-gimnasio/examen-convocatoria-final (main)
$ curl -s -i -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"edad": 35}'
HTTP/1.1 401 Unauthorized
date: Wed, 09 Dec 2026 18:41:02 GMT
server: uvicorn
content-length: 31
content-type: application/json

{"detail":"API key incorrecta"}
```

## 5. Frontend conectado

Captura de `http://localhost:8501` con una predicción. Guárdala en esta carpeta
como `frontend.png`.

## 6. Nota orientativa

```bash
uv run --no-project python scripts/nota.py
```

```
Ejecutando tests del backend...

Bloque                          Tests       Puntos
A - Proyecto y entorno           5/5      1.50 / 1.5
B - Datos y preprocesado        13/13     2.50 / 2.5
C - Contrato, modelo y API      33/33     3.50 / 3.5

D - Despliegue con Docker Compose
  [ ] Backend en contenedor responde en :8000/health (0.75)
  [ ] POST /predict: 200 con la clave de .env y 401 sin ella (0.75)
  [ ] Frontend en contenedor responde en :8501 (0.5)
  [ ] El frontend llega al backend por la red de compose (0.5)
D - Despliegue                            0.00 / 2.5

NOTA ORIENTATIVA                          7.50 / 10
```
