# Demo evidence export

Run from the repository root with Python 3.12. Export a media inventory with SHA-256 hashes and blank labels:

```sh
python scripts/export_demo_results.py
```

With the backend already running and its deployed commit recorded, collect actual responses:

```sh
python scripts/export_demo_results.py --api-url http://127.0.0.1:8000 --backend-revision YOUR_BACKEND_COMMIT --mode quick
```

Use `--mode deep` for comprehensive video analysis. Images use the comprehensive image endpoint in both modes. Use `--media-dir frontend/public/demos` to select a smaller directory. Each file receives a JSON record. `results.csv` contains scores, confidence, elapsed request time, hashes, and status. Raw API responses are preserved in JSON. Failures produce records and a nonzero exit code. Use a new `--output` directory to preserve each run.

On pushes and PRs, Demo evidence uploads an inventory artifact. Existing CI/CD validates media decoding and builds the frontend. For inference in Actions, set repository variables `VERITAS_API_URL` and `VERITAS_BACKEND_REVISION`, then manually run Demo evidence with `run_inference` enabled. The backend must be reachable from GitHub's runner and support unauthenticated requests. Requests upload the repository's public media sequentially.

The backend's current response does not identify checkpoint revisions. Each record marks that field as unreported. Record the exact weights separately. Demo media includes logos, UI screenshots, portraits, and videos whose ground truth has not been established. Verify labels and build a held-out dataset before calculating accuracy, F1, or ROC-AUC. Scores from this pipeline apply to this implementation. A XceptionNet-CBAM evaluation requires the corresponding model and checkpoints.
