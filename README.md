# final-ingsoft-liendo-suleivi Ingeniería de Software
**Alumno:** Suleivi Liendo
**Materia:** Ingeniería de Software

Aplicación mínima contenerizada que muestra datos del alumno.

## Pasos para ejecutar el proyecto

### 1. Construir la imagen
Ubicarse en la carpeta del proyecto y ejecutar:
```bash
docker build -t final-ingsoft-liendo .

docker run -p 5000:8080 final-ingsoft-liendo

Abrir el navegador en: http://localhost:5000