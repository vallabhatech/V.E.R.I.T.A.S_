"""Export traceable demo records and optional live API responses (Python stdlib only)."""
import argparse
import csv
import hashlib
import json
import math
import mimetypes
import subprocess
import time
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {'.jpg', '.jpeg', '.png', '.bmp', '.webp'}
VIDEOS = {'.mp4', '.avi', '.mov', '.mkv'}


def analyze(path, base_url, mode, timeout):
    kind = 'image' if path.suffix.lower() in IMAGES else 'video'
    endpoint = f'/analyze/{kind}/{"comprehensive" if mode == "deep" or kind == "image" else "quick"}'
    boundary = uuid.uuid4().hex
    mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    # Send a generated filename to avoid collisions and unsafe upload names.
    filename = uuid.uuid4().hex + path.suffix.lower()
    body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
            f'filename="{filename}"\r\nContent-Type: {mime}\r\n\r\n').encode()
    body += path.read_bytes() + f'\r\n--{boundary}--\r\n'.encode()
    request = urllib.request.Request(base_url.rstrip('/') + endpoint, data=body,
                                    headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        payload = json.load(response)
    return endpoint, payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--media-dir', type=Path, default=ROOT / 'frontend/public')
    parser.add_argument('--output', type=Path, default=ROOT / 'artifacts/demo-results')
    parser.add_argument('--api-url', help='Running trusted backend, e.g. http://127.0.0.1:8000')
    parser.add_argument('--backend-revision', help='Commit deployed on the backend')
    parser.add_argument('--mode', choices=['quick', 'deep'], default='quick')
    parser.add_argument('--timeout', type=int, default=900)
    args = parser.parse_args()
    if args.api_url and not args.backend_revision:
        parser.error('--backend-revision is required with --api-url')
    files = sorted(p for p in args.media_dir.rglob('*') if p.suffix.lower() in IMAGES | VIDEOS)
    if not files:
        parser.error('No supported media files found')
    args.output.mkdir(parents=True, exist_ok=True)
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    rows = []
    for path in files:
        relative = path.relative_to(args.media_dir).as_posix()
        identifier = hashlib.sha256(relative.encode()).hexdigest()[:16]
        record = dict(file=relative, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                      size_bytes=path.stat().st_size, true_label='',
                      source_revision=revision, backend_revision=args.backend_revision,
                      model_checkpoint='unreported by API', mode=args.mode,
                      created_at=datetime.now(timezone.utc).isoformat(),
                      score=None, confidence=None, runtime_seconds=None,
                      status='awaiting_inference')
        if args.api_url:
            started = time.perf_counter()
            try:
                endpoint, payload = analyze(path, args.api_url, args.mode, args.timeout)
                record.update(endpoint=endpoint, raw_response=payload)
                if not isinstance(payload, dict) or 'error' in payload:
                    raise ValueError('API returned an invalid or error response')
                for key in ('final_score', 'confidence'):
                    value = payload.get(key)
                    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
                        raise ValueError(f'Invalid {key}: {value!r}')
                record.update(score=payload['final_score'], confidence=payload['confidence'],
                              risk_level=payload.get('risk_level'), status='completed')
            except Exception as error:
                record.update(status='failed', error=str(error))
            finally:
                record['runtime_seconds'] = round(time.perf_counter() - started, 4)
        (args.output / f'{identifier}.json').write_text(json.dumps(record, indent=2, allow_nan=False), encoding='utf-8')
        rows.append({key: record.get(key) for key in (
            'file', 'sha256', 'true_label', 'score', 'confidence', 'runtime_seconds', 'status')})
    with (args.output / 'results.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    failed = sum(row['status'] == 'failed' for row in rows)
    summary = f'{len(rows)} media records exported. {failed} failed. Inference enabled: {bool(args.api_url)}.'
    (args.output / 'summary.md').write_text(summary + '\n\nGround-truth labels and checkpoint revisions require verification before research evaluation.\n', encoding='utf-8')
    print(summary)
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
