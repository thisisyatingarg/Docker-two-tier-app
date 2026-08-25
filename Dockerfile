FROM python:3.9-slim

WORKDIR /app

RUN apt-get update -y \
   && apt-get upgrade -y \
   && apt-get install -y gcc default-libmysqlclient-dev pkg-config \
   && rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --shell /bin/sh appuser

COPY requirements.txt .

RUN pip install mysqlclient
RUN pip install -r requirements.txt

COPY . .

RUN chown -R appuser:appuser /app
USER appuser

CMD ["python","app.py"]


