FROM python:3.9-slim
ENV PYTHONUNBUFFERED=1
RUN pip install pika
WORKDIR /app
COPY receive.py .
CMD ["python", "receive.py"]