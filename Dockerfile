FROM python:3.12-bookworm

WORKDIR /usr/src/back

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY alembic.ini ./
COPY .env ./
COPY ./src/main.py .

ENTRYPOINT ["python", "./main.py"]
