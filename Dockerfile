FROM python:3.12-slim

WORKDIR /script

RUN pip install --upgrade pip

COPY script/ ./script/
COPY sql/ ./sql/

RUN mkdir -p /data

CMD ["python", "script/main.py"]