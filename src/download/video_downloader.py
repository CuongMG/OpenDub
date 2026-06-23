from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from yt_dlp import YoutubeDL

@dataclass(frozen=True)
class DownloadResult:
    video_id: str
    video_path: Path
    audio_wav_path: Path
    workdir: Path


def _run_ffmpeg_extract_wav(*, video_path: Path, audio_wav_path: Path) -> None:
    audio_wav_path.parent.mkdir(parents=True, exist_ok=True)

    # STT-friendly format:
    # - mono
    # - 24000 Hz
    # - PCM S16LE

    cmd = [
        'ffmpeg',
        "-y",
        "-i",
        str(video_path),
        "-vn",
        "-acodec",
        "pcm_s16le",
        "-ar",
        "24000",
        "-ac",
        "1",
        str(audio_wav_path),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)



def _is_probably_valid_wav(p: Path, min_bytes: int = 1024 * 100) -> bool:
    try:
        return p.exists() and p.stat().st_size >= min_bytes
    except OSError:
        return False


def _infer_video_id_from_url(url: str) -> str:
    # best-effort fallback; yt-dlp is source of truth when possible.
    m = re.search(r"v=([\w-]{6,})", url)
    return m.group(1) if m else "unknown"


def download_and_prepare_audio(
    url: str,
    *,
    workdir: Path,
    cookiesfrombrowser: Optional[str] = None,
    min_wav_bytes: int = 1024 * 100,
    ffmpeg_path: Optional[str] = None,
) -> DownloadResult:
    """Download a video URL (any site supported by yt-dlp) and prepare audio for ASR.

    Outputs (workdir):

      - cache/<video_id>.mp4
      - cache/<video_id>.wav (mono PCM S16LE 24000Hz)

    Notes:
      - If a site needs auth/cookies, pass `cookiesfrombrowser` when possible
        (yt-dlp feature: cookiesfrombrowser).
    """

    workdir = Path(workdir)
    cache_dir = workdir / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    outtmpl = str(cache_dir / "%(id)s.%(ext)s")

    ydl_opts: Dict[str, Any] = {
        "format": "bestvideo[ext=mp4][vcodec^=avc]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "outtmpl": outtmpl,
        "merge_output_format": "mp4",
        "quiet": True,
        "no_warnings": True,
    }
    if cookiesfrombrowser:
        ydl_opts["cookiesfrombrowser"] = (cookiesfrombrowser.lower(),)

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = str(info.get("id") or _infer_video_id_from_url(url))
        video_path = cache_dir / f"{video_id}.mp4"
        audio_wav_path = cache_dir / f"{video_id}.wav"

    if not video_path.exists():
        raise FileNotFoundError(f"Expected merged video not found: {video_path}")


    if not _is_probably_valid_wav(audio_wav_path, min_bytes=min_wav_bytes):
        _run_ffmpeg_extract_wav(video_path=video_path, audio_wav_path=audio_wav_path)

        if not _is_probably_valid_wav(audio_wav_path, min_bytes=min_wav_bytes):
            raise RuntimeError(f"Extracted wav is suspiciously small: {audio_wav_path}")

    return DownloadResult(
        video_id=video_id,
        video_path=video_path,
        audio_wav_path=audio_wav_path,
        workdir=workdir,
    )

