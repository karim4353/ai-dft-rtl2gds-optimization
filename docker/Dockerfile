FROM python:3.10-slim
WORKDIR /workspace
COPY . /workspace
RUN pip install -r ml/requirements.txt
CMD ["bash","-lc","python bench/run_experiment.py"]