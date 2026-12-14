FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY engine.py server.py clip.onnx head.npz index.html framegrade.js CLIP-LICENSE.txt ./
USER 65534
EXPOSE 8796
CMD ["gunicorn","--workers","1","--bind","0.0.0.0:8796","server:api"]
