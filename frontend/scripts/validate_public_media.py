import argparse
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image


IMAGE_EXTENSIONS = {".bmp", ".gif", ".jpeg", ".jpg", ".png", ".webp", ".svg"}
VIDEO_EXTENSIONS = {".avi", ".mkv", ".mov", ".mp4"}
REQUIRED_DEMOS = {
    "demos/dashboard.png",
    "demos/landing_page.png",
    "demos/risk_assessment.png",
    "demos/upload.png",
    "demos/veritas.jpeg",
    "demos/veritas_demo.mp4",
    "demos/veritas_image_test.mp4",
}


def validate_image(path: Path) -> None:
    if path.suffix.lower() == ".svg":
        root = ET.parse(path).getroot()
        if root.tag.rsplit("}", 1)[-1] != "svg":
            raise ValueError(f"{path} does not contain an SVG root element")
        return

    with Image.open(path) as image:
        image.verify()
    with Image.open(path) as image:
        image.load()
        if image.width < 1 or image.height < 1:
            raise ValueError(f"{path} has invalid dimensions")


def validate_video(path: Path, ffmpeg: str | None) -> None:
    if path.stat().st_size < 12:
        raise ValueError(f"{path} is too small to be a valid video")
    with path.open("rb") as media_file:
        if media_file.read(8)[4:] != b"ftyp":
            raise ValueError(f"{path} is missing the MP4 file-type signature")

    if ffmpeg is None:
        return
    subprocess.run(
        [ffmpeg, "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate public images and decode public videos."
    )
    parser.add_argument(
        "--skip-video-decode",
        action="store_true",
        help="Check MP4 signatures without decoding (for environments without FFmpeg).",
    )
    args = parser.parse_args()

    public_dir = Path(__file__).resolve().parents[1] / "public"
    missing = sorted(
        relative
        for relative in REQUIRED_DEMOS
        if not (public_dir / relative).is_file()
    )
    if missing:
        print(f"Missing required demo assets: {', '.join(missing)}", file=sys.stderr)
        return 1

    media_files = sorted(
        path
        for path in public_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS | VIDEO_EXTENSIONS
    )
    ffmpeg = None if args.skip_video_decode else shutil.which("ffmpeg")
    if not args.skip_video_decode and ffmpeg is None:
        print("FFmpeg is required to decode public videos.", file=sys.stderr)
        return 1

    image_count = 0
    video_count = 0
    try:
        for path in media_files:
            if path.suffix.lower() in IMAGE_EXTENSIONS:
                validate_image(path)
                image_count += 1
            else:
                validate_video(path, ffmpeg)
                video_count += 1
    except (OSError, ET.ParseError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Invalid public media: {error}", file=sys.stderr)
        return 1

    print(f"Validated {image_count} images and {video_count} videos in {public_dir}.")
    if args.skip_video_decode:
        print("Video decoding was skipped; MP4 signatures were checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
