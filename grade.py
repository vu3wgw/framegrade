"""Grade local animation stills using the frozen FrameGrade 6 build."""
import argparse
import json
import sys
from pathlib import Path
from engine import Scorer, Image

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--self-test", action="store_true", help="Verify build and repeated inference")
    args = parser.parse_args()
    if not args.files and not args.self_test:
        parser.error("supply at least one file or --self-test")
    model = Scorer()
    if model.build != "a6767448dc85fb97":
        parser.error("Unexpected model build. Restore engine.py, clip.onnx and head.npz from the original checkout.")
    if args.self_test:
        from io import BytesIO
        buf = BytesIO()
        Image.linear_gradient("L").convert("RGB").save(buf, format="PNG")
        first = model.score(buf.getvalue())
        if first != model.score(buf.getvalue()) or not 0 <= first["quality"] <= 100:
            raise SystemExit("Inference check failed")
        print(json.dumps({"self_test":"passed", "build":model.build}),flush=True)
    failed = False
    for path in args.files:
        try:
            with path.open("rb") as f:
                result = model.score(f.read(12582913))
        except (OSError, ValueError, Image.DecompressionBombError, OverflowError, SyntaxError) as exc:
            result = {"error":str(exc)}
            failed = True
        print(json.dumps({"file":path.name, **result}), flush=True)
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
