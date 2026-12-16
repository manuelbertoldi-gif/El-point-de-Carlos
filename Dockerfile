# El Point de Carlos — imagen mínima, sin dependencias externas
FROM python:3.12-slim

WORKDIR /app
COPY pesca/ ./pesca/
COPY docs/ ./docs/
COPY servidor.py iniciar.sh ./

ENV PYTHONUNBUFFERED=1
ENV PORT=8766
EXPOSE 8766

# El servidor escucha en 0.0.0.0 cuando hay PORT definido
CMD ["python3", "servidor.py"]
