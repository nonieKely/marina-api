FROM python:3.11-bookworm

RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
      build-essential ocaml m4 curl pkg-config libffi-dev ca-certificates && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /examen3

COPY marina/ ./marina/
WORKDIR /examen3/marina

# Nettoyer d'éventuels anciens artefacts et reconstruire
RUN rm -f *.cmo *.cmi *.cmx *.o marina || true
RUN make

RUN ls -l && find . -maxdepth 1 -type f -executable

WORKDIR /examen3

COPY API/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY API/api.py .
RUN chmod +x ./marina/marina
ENV MARINA_BIN=./marina/marina

EXPOSE 5000
CMD ["python", "api.py"]
