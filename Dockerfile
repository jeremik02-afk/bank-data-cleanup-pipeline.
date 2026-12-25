FROM python:3.12-slim
WORKDIR /app
RUN python -m pip install --no-cache-dir pandas==2.2.3 numpy==2.3.5
COPY src/ src/
COPY run_pipeline.py .
ENTRYPOINT ["python", "run_pipeline.py"]
CMD ["--output", "/output"]
