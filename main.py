from __future__ import annotations

import argparse
from pathlib import Path

from src.download.video_downloader import download_and_prepare_audio



def main() -> None:
    parser = argparse.ArgumentParser(description="OpenDub - Phase 1 core")
    parser.add_argument("--url", default=None, help="YouTube URL (Module 1 test)")
    parser.add_argument("--workdir", default=".opendub_work", help="Workdir for cache/output")
    parser.add_argument(
        "--cookiesfrombrowser",
        default=None,
        help="chrome|edge|firefox (optional, for age-restricted videos)",
    )

    args = parser.parse_args()


    # --- Module 1: Download ---
    if args.url:
        res = download_and_prepare_audio(
            args.url,
            workdir=Path(args.workdir),
            cookiesfrombrowser=args.cookiesfrombrowser,
        )

        print("\n=== Module 1 result ===")
        print("video_id:", res.video_id)
        print("video_path:", res.video_path)
        print("audio_wav_path:", res.audio_wav_path)


    else:
        print("OpenDub OK. Use --url to download or --stt to transcribe audio.")
        print("Use --list-engines to see available STT engines.")
