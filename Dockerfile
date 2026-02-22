FROM python:3.11-slim

# Install dependencies
RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy project
COPY . /opt/airflow/
WORKDIR /opt/airflow/