FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/ .
# Folder shared by all services, writable by the unprivileged user.
RUN mkdir /data && chown nobody /data
USER nobody
