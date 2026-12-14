"""
Error analysis dari hasil wer_evaluation.py.

Usage (dari folder utama proyek):
  python evaluation/error_analysis.py                    # memakai file hasil terbaru
  python evaluation/error_analysis.py evaluation/results/wer_XXXX.json

Untuk setiap bahasa dan kondisi, skrip menampilkan:
  - semua pasangan kesalahan per file: substitusi (REF -> HYP), penghapusan (REF -> -), penyisipan (- -> HYP)
  - kata yang paling sering salah
Hasil juga disimpan ke evaluation/results/error_analysis.md untuk dibaca ulang saat menulis laporan.
Skrip hanya MEMBACA hasil; tidak ada angka yang diubah.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import jiwer

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "evaluation" / "results"


def latest_wer_file() -> Path:
    files = sorted(RESULTS.glob("wer_*.json"))
    if not files:
        raise SystemExit("Belum ada file wer_*.json di evaluation/results/. Jalankan wer_evaluation.py dulu.")
    return files[-1]


def errors_of(ref: str, hyp: str):
    out = jiwer.process_words(ref, hyp)
    rw, hw = ref.split(), hyp.split()
    subs, dels, ins = [], [], []
    for chunk in out.alignments[0]:
        if chunk.type == "substitute":
            subs += list(zip(rw[chunk.ref_start_idx:chunk.ref_end_idx], hw[chunk.hyp_start_idx:chunk.hyp_end_idx]))
        elif chunk.type == "delete":
            dels += rw[chunk.ref_start_idx:chunk.ref_end_idx]
        elif chunk.type == "insert":
            ins += hw[chunk.hyp_start_idx:chunk.hyp_end_idx]
    return subs, dels, ins


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else latest_wer_file()
    data = json.loads(path.read_text(encoding="utf-8"))
    groups = defaultdict(list)
    for r in data["per_file"]:
        groups[(r["language"], r["condition"])].append(r)

    lines = [f"# Error analysis\n\nSumber: `{path.name}`\n"]
    for (lang, cond) in sorted(groups):
        lines.append(f"\n## {lang} / {cond}\n")
        all_subs, all_dels, all_ins = Counter(), Counter(), Counter()
        for r in groups[(lang, cond)]:
            subs, dels, ins = errors_of(r["reference"], r["hypothesis"])
            all_subs.update(subs); all_dels.update(dels); all_ins.update(ins)
            lines.append(f"**{r['audio']}** (WER {r['wer']:.3f}; S={len(subs)} D={len(dels)} I={len(ins)})")
            if subs:
                lines.append("- substitusi: " + "; ".join(f"{a} -> {b}" for a, b in subs))
            if dels:
                lines.append("- hilang (deletion): " + ", ".join(dels))
            if ins:
                lines.append("- tambahan (insertion): " + ", ".join(ins))
            lines.append("")
        lines.append(f"Substitusi paling sering: {', '.join(f'{a}->{b} ({n}x)' for (a, b), n in all_subs.most_common(8)) or '-'}")
        lines.append(f"Penghapusan paling sering: {', '.join(f'{w} ({n}x)' for w, n in all_dels.most_common(8)) or '-'}")
        lines.append(f"Penyisipan paling sering: {', '.join(f'{w} ({n}x)' for w, n in all_ins.most_common(8)) or '-'}")

    text = "\n".join(lines)
    print(text)
    out = RESULTS / "error_analysis.md"
    out.write_text(text + "\n", encoding="utf-8")
    print(f"\nDisimpan ke {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
