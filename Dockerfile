# FastAPI想定のCloud Run用ミニマルDockerfile（必要に応じて修正）
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# 例: requirements.txt は同ディレクトリに置く
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# アプリ本体をコピー（main.py 内の FastAPI インスタンスを main:app と仮定）
COPY . /app

ENV PORT=8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
