"""PCM WAV analysis using only Python's standard library.

Supports uncompressed integer PCM with 8/16/24/32-bit sample widths.
Reports sample peak, RMS and crest factor, not true peak or LUFS.
"""
from __future__ import annotations

import argparse
import json
import math
import struct
import wave
from pathlib import Path


def _samples(raw: bytes, width: int):
    if width == 1:
        return ((x - 128) / 128.0 for x in raw)
    if width == 2:
        return (v / 32768.0 for (v,) in struct.iter_unpack("<h", raw))
    if width == 3:
        def decode():
            for i in range(0, len(raw), 3):
                value = int.from_bytes(raw[i:i + 3], "little", signed=True)
                yield value / 8388608.0
        return decode()
    if width == 4:
        return (v / 2147483648.0 for (v,) in struct.iter_unpack("<i", raw))
    raise ValueError(f"Unsupported PCM sample width: {width} bytes")


def _dbfs(amplitude: float) -> float | None:
    return 20.0 * math.log10(amplitude) if amplitude > 0 else None


def analyze_wav(path: str | Path) -> dict:
    """Return descriptive audio measurements for an integer PCM WAV file.

    A None dBFS value means silence (-infinity dBFS).
    Measurements are pooled over all channels.
    """
    with wave.open(str(path), "rb") as wav:
        if wav.getcomptype() != "NONE":
            raise ValueError("Only uncompressed integer PCM WAV is supported")
        rate = wav.getframerate()
        channels = wav.getnchannels()
        width = wav.getsampwidth()
        frames = wav.getnframes()
        if rate <= 0 or channels <= 0:
            raise ValueError("Invalid WAV format")
        if width not in (1, 2, 3, 4):
            raise ValueError("Unsupported integer PCM bit depth")
        count = 0
        squared_sum = 0.0
        peak = 0.0
        while True:
            chunk = wav.readframes(8192)
            if not chunk:
                break
            for sample in _samples(chunk, width):
                magnitude = abs(sample)
                peak = max(peak, magnitude)
                squared_sum += sample * sample
                count += 1
    rms = math.sqrt(squared_sum / count) if count else 0.0
    peak_db = _dbfs(peak)
    rms_db = _dbfs(rms)
    return {
        "sample_rate_hz": rate,
        "channels": channels,
        "duration_seconds": frames / rate,
        "bit_depth": width * 8,
        "sample_peak_dbfs": peak_db,
        "rms_dbfs": rms_db,
        "crest_factor_db": peak_db - rms_db if peak_db is not None and rms_db is not None else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze an integer PCM WAV file")
    parser.add_argument("wav", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze_wav(args.wav), indent=2))


if __name__ == "__main__":
    main()
