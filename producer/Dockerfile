FROM python:3.9-slim
ENV PYTHONUNBUFFERED=1
RUN pip install pika
WORKDIR /app
COPY send.py .
CMD ["python", "send.py"]