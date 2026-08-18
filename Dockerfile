FROM python:3.11-slim AS base
WORKDIR /app

# install build deps + full extras
COPY pyproject.toml setup.py README.md ./
COPY plugforge ./plugforge
RUN pip install --no-cache-dir -e ".[full]"

EXPOSE 8000
ENV PLUGFORGE_STORE=/data
VOLUME ["/data"]

CMD ["plugforge", "serve", "--host", "0.0.0.0", "--port", "8000"]
