FROM apache/airflow:3.4.1-python3.12

COPY requirements.txt /tmp/requirements.txt

RUN python -m venv /home/airflow/project-venv \
    && /home/airflow/project-venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt