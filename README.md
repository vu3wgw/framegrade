# FrameGrade 6.0.0 · experimental still quality model

This standalone edition uses local CPU inference. It has no Luna, ChatGPT, API key or ongoing inference billing dependency. It scores animation stills for visual quality. It does not estimate how many viewers like a frame, gaze probability or motion quality. It does not update itself.

## Grade a still immediately

This private repository includes the frozen model weights. Give a code-enabled assistant access to this repo and attach the original frames. A chat that can only browse GitHub cannot run the scorer.

> Read AGENTS.md in vu3wgw/framegrade, run grade.py on my attached image files, and report the actual FrameGrade 6 scores and coverage in upload order. If execution fails, explain why.

From a terminal with authenticated Git access and Python 3.14, use the following commands.

```sh
git clone https://github.com/vu3wgw/framegrade.git
cd framegrade
python -m venv .venv
# macOS / Linux
. .venv/bin/activate
# Windows PowerShell users can instead run .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python grade.py --self-test
python grade.py -- "frame.png" "second.jpg"
```

The CLI prints one JSON object per file, including quality, coverage, input SHA-256, version and build. Build a6767448dc85fb97 includes fixed weights. No separate model download, server or API token is required after setup. For an upload-only sandbox, extract the full GitHub source ZIP first. Keep engine.py byte-for-byte intact. Read AGENTS.md for the reporting protocol.

## Local use
Unzip first. Windows with Python 3.14 on PATH can run Start.cmd. Otherwise use a virtual environment, run pip install -r requirements.txt and python server.py in this folder. Open http://127.0.0.1:8796 and drop in files. First installation requires access to Python packages. FG_PORT changes the local port. The local server binds to loopback. Stop it with Ctrl+C.

## Other users
For consistent scores, point every plugin at one centrally hosted, unchanged build. Deploy behind an HTTPS gateway with authentication, upload limits and rate limits. Protect the gateway even if the app token is enabled. The included Dockerfile is an untested deployment example. Use a trusted host. Do not expose the development server. Set FG_TOKEN to a random server-side secret for optional bearer authentication. Browser users enter it themselves. Never ship tokens inside the widget. Use a same-origin proxy for individual user accounts. Set FG_ORIGINS to comma-separated exact HTTPS origins for cross-origin widgets. Images go to the configured server, which decodes them in memory. Check logging and retention at your gateway.

    docker build -t framegrade:6 .
    docker run --rm -p 127.0.0.1:8796:8796 -e FG_TOKEN framegrade:6

## Plugin
Paste into your own website, replacing the example origin. The plugin accepts batches and exports JSON. It is a web component, not a browser extension. No build tools required.

    <script src="https://score.example.org/framegrade.js"></script>
    <frame-grade endpoint="https://score.example.org"></frame-grade>
    <script>
      document.addEventListener('framegrade-result', event => console.log(event.detail))
    </script>

## API
GET /health returns build, version, auth. POST /v1/score accepts raw bytes, no multipart or base64. Send Content-Length. One static PNG, JPEG or WebP, 32 px minimum per side, 16 MP and 12 MiB maximum. For auth add Authorization: Bearer TOKEN.

    curl --data-binary @frame.png -H "Content-Type: application/octet-stream" http://127.0.0.1:8796/v1/score

Response fields are version, build, sha256 of original bytes, quality (integer 0–100) and coverage (reference, estimated or distant based on kernel similarity). Coverage is a heuristic, not a probability. Save build ID and hash with scores. Keep one runtime and CPU configuration for production. Quantized kernels and image decoders can differ on other machines. The build ID hashes the weights and engine source only. Do not silently replace an existing version. Crops, recompression, added text and screenshots of the same frame can change results.

## Model and limitations
136 single-reviewer judgments on chat and film stills, including earlier assistant estimates and new ratings from reference sheets. No human survey, no Luna labels. The fixed nonlinear regression combines CLIP image embeddings with handcrafted multiscale edge, luminance and colour statistics. Images are EXIF oriented, flattened over grey and resized to 224 square. The model is trained to reproduce overall ratings. It does not execute seven independent judgments. The fitted scores are highly overfit. The training library overrepresents polished animation. Novel styles, small faces and poor renders are especially uncertain.

validation.csv lists target, grouped cross-validation estimate and fitted result. Whole films and both green references were withheld together by group, other uploads individually. These checks are internal diagnostics. The same reviewer saw all images. Mean absolute error 5.57, median 4, 48/136 within two, Pearson correlation 0.16. The fitted green 48 is a training target. Without either green example its estimate was 83. Do not use as an automatic acceptance gate.

repeats.json records raw results from two local processes with 4 requests per file across 6 files including one unseen screenshot. No scoring cache. All repeats agreed on this machine. For a fresh smoke test run python check.py path/to/frame.png against a running local API.

## Attribution
clip.onnx is Xenova/clip-vit-base-patch32 onnx/vision_model_quantized.onnx, revision 6b7c523703ae26e39be4b03774966f8571c7f523, SHA256 583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299.
https://huggingface.co/Xenova/clip-vit-base-patch32
Original CLIP copyright OpenAI, MIT license in CLIP-LICENSE.txt. Training images are not distributed. head.npz contains derived support features and regression weights.

