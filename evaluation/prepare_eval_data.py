"""
Siapkan data evaluasi dari rekaman .m4a + CSV transkrip (hasil ekspor Google Sheets).

Hasil:
  evaluation/clips/<file_id>.wav     (16 kHz, mono, 16-bit, format yang dibaca skrip evaluasi)
  evaluation/manifest.csv            (audio_path,reference,language,condition_note)

Contoh (jalankan dari folder utama proyek):
  python evaluation/prepare_eval_data.py \
      --eng-csv ~/Downloads/Eng.csv  --eng-audio ~/Downloads/Eng \
      --indo-csv ~/Downloads/Indo.csv --indo-audio ~/Downloads/Indo

Kolom CSV yang dibutuhkan (sama seperti di Google Sheets): file_id, nama_file_audio, transkrip
Tidak butuh ffmpeg: file diubah memakai PyAV (sudah terpasang bersama streamlit-webrtc).
Opsi --split test hanya memakai 5 file test per bahasa (sama dengan notebook model).
"""
from __future__ import annotations

import argparse
import csv
import sys
import wave
from pathlib import Path

import numpy as np

SAMPLE_RATE = 16000
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "evaluation"

# Pembagian test dari notebook asr_comparison_en_id (SEED=42, 5 file test per bahasa)
NOTEBOOK_TEST = {
    "en": {"eng_01", "eng_02", "eng_09", "eng_16", "eng_18"},
    "id": {"indo_05", "indo_06", "indo_16", "indo_17", "indo_20"},
}


def to_wav_16k_mono(src: Path, dst: Path) -> float:
    """Decode any audio file (m4a, mp3, wav...) to 16 kHz mono PCM16 WAV. Returns duration in seconds."""
    import av

    resampler = av.AudioResampler(format="s16", layout="mono", rate=SAMPLE_RATE)
    chunks: list[np.ndarray] = []
    with av.open(str(src)) as container:
        stream = next((s for s in container.streams if s.type == "audio"), None)
        if stream is None:
            raise ValueError("tidak ada audio di file ini")
        for frame in container.decode(stream):
            for out in resampler.resample(frame):
                chunks.append(out.to_ndarray().reshape(-1))
        for out in resampler.resample(None):          # kosongkan sisa buffer
            chunks.append(out.to_ndarray().reshape(-1))
    if not chunks:
        raise ValueError("audio kosong")
    samples = np.concatenate(chunks).astype(np.int16)
    dst.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(samples.tobytes())
    return len(samples) / SAMPLE_RATE


def read_rows(csv_path: Path) -> list[dict]:
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"CSV kosong: {csv_path}")
    # nama kolom dibuat tidak sensitif huruf besar/kecil dan spasi
    norm = lambda s: s.strip().lower()
    fixed = [{norm(k): v for k, v in r.items() if k} for r in rows]
    for col in ("file_id", "nama_file_audio", "transkrip"):
        if col not in fixed[0]:
            raise SystemExit(f"{csv_path}: kolom '{col}' tidak ada. Kolom yang ada: {list(fixed[0])}")
    return fixed


def find_audio(folder: Path, name: str) -> Path | None:
    exact = folder / name
    if exact.exists():
        return exact
    for p in folder.iterdir():          # toleransi huruf besar/kecil
        if p.name.lower() == name.strip().lower():
            return p
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--eng-csv", type=Path)
    ap.add_argument("--eng-audio", type=Path)
    ap.add_argument("--indo-csv", type=Path)
    ap.add_argument("--indo-audio", type=Path)
    ap.add_argument("--split", choices=["all", "test"], default="all",
                    help="all = semua file (default); test = hanya 5 file test per bahasa dari notebook")
    args = ap.parse_args()

    jobs = []
    if args.eng_csv and args.eng_audio:
        jobs.append(("en", args.eng_csv.expanduser(), args.eng_audio.expanduser()))
    if args.indo_csv and args.indo_audio:
        jobs.append(("id", args.indo_csv.expanduser(), args.indo_audio.expanduser()))
    if not jobs:
        print("Isi minimal satu pasang: --eng-csv + --eng-audio, atau --indo-csv + --indo-audio.")
        return 1

    manifest, problems, total = [], [], 0.0
    for lang, csv_path, audio_dir in jobs:
        if not csv_path.exists() or not audio_dir.is_dir():
            print(f"[{lang}] CSV atau folder audio tidak ditemukan: {csv_path} | {audio_dir}")
            return 1
        for row in read_rows(csv_path):
            fid = row["file_id"].strip().lower()
            if args.split == "test" and fid not in NOTEBOOK_TEST[lang]:
                continue
            src = find_audio(audio_dir, row["nama_file_audio"].strip())
            if src is None:
                problems.append(f"{fid}: file '{row['nama_file_audio']}' tidak ada di {audio_dir}")
                continue
            dst = OUT_DIR / "clips" / f"{fid}.wav"
            try:
                dur = to_wav_16k_mono(src, dst)
            except Exception as exc:  # noqa: BLE001
                problems.append(f"{fid}: gagal diubah ({exc})")
                continue
            total += dur
            manifest.append({"audio_path": f"clips/{fid}.wav", "reference": row["transkrip"].strip(),
                             "language": lang, "condition_note": ""})
            print(f"ok  {fid:10s} {dur:5.1f}s  -> {dst.relative_to(ROOT)}")

    if not manifest:
        print("Tidak ada file yang berhasil diproses.")
        for p in problems:
            print("  !", p)
        return 1
    out = OUT_DIR / "manifest.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["audio_path", "reference", "language", "condition_note"])
        w.writeheader()
        w.writerows(manifest)
    print(f"\nSelesai: {len(manifest)} file, total {total / 60:.1f} menit. Manifest: {out.relative_to(ROOT)}")
    if problems:
        print("\nPERHATIAN, ada yang gagal:")
        for p in problems:
            print("  !", p)
    print("\nBerikutnya, jalankan:")
    print("  python evaluation/wer_evaluation.py evaluation/manifest.csv --conditions baseline noise_10db speed_1.25")
    return 0


if __name__ == "__main__":
    sys.exit(main())
