# Error analysis

Sumber: `wer_20261214_190203.json`


## en / baseline

**eng_01.wav** (WER 0.031; S=0 D=0 I=2)
- tambahan (insertion): at, on

**eng_02.wav** (WER 0.042; S=2 D=1 I=0)
- substitusi: detail -> detailed; to -> i
- hilang (deletion): also

**eng_09.wav** (WER 0.185; S=9 D=0 I=3)
- substitusi: python -> and; written -> and; ai -> i; used -> use; codebert -> codebird; analysis -> analyzes; this -> these; project -> projects; learned -> learn
- tambahan (insertion): fight, right, sut

**eng_16.wav** (WER 0.000; S=0 D=0 I=0)

**eng_18.wav** (WER 0.014; S=0 D=0 I=1)
- tambahan (insertion): better

Substitusi paling sering: detail->detailed (1x), to->i (1x), python->and (1x), written->and (1x), ai->i (1x), used->use (1x), codebert->codebird (1x), analysis->analyzes (1x)
Penghapusan paling sering: also (1x)
Penyisipan paling sering: at (1x), on (1x), fight (1x), right (1x), sut (1x), better (1x)

## en / noise_10db

**eng_01.wav** (WER 0.141; S=0 D=0 I=9)
- tambahan (insertion): a, number, of, research, projects, on, and, technical, skills

**eng_02.wav** (WER 0.181; S=6 D=1 I=6)
- substitusi: responsible -> role; detail -> details; small -> more; to -> i; time -> account; tasks -> task
- hilang (deletion): also
- tambahan (insertion): as, one's, that, a, better, user

**eng_09.wav** (WER 0.138; S=8 D=0 I=1)
- substitusi: written -> rightened; ai -> i; used -> use; codebert -> codebird; stylometric -> phyelometric; analysis -> analyzers; encouraged -> encourages; me -> you
- tambahan (insertion): sac

**eng_16.wav** (WER 0.027; S=1 D=0 I=1)
- substitusi: proudest -> product
- tambahan (insertion): 2

**eng_18.wav** (WER 0.111; S=1 D=0 I=7)
- substitusi: balance -> challenge
- tambahan (insertion): also, work, with, my, colleagues, i, the

Substitusi paling sering: responsible->role (1x), detail->details (1x), small->more (1x), to->i (1x), time->account (1x), tasks->task (1x), written->rightened (1x), ai->i (1x)
Penghapusan paling sering: also (1x)
Penyisipan paling sering: a (2x), number (1x), of (1x), research (1x), projects (1x), on (1x), and (1x), technical (1x)

## en / speed_1.25

**eng_01.wav** (WER 0.109; S=0 D=0 I=7)
- tambahan (insertion): at, engineering, and, i'm, in, the, field

**eng_02.wav** (WER 0.097; S=3 D=0 I=4)
- substitusi: detail -> of; to -> i; tasks -> taxed
- tambahan (insertion): detailed, improve, i, tax

**eng_09.wav** (WER 0.169; S=8 D=0 I=3)
- substitusi: written -> rightened; ai -> i; used -> use; codebert -> codebird; stylometric -> metric; analysis -> analyzes; this -> these; project -> projects
- tambahan (insertion): the, sap, style

**eng_16.wav** (WER 0.014; S=1 D=0 I=0)
- substitusi: proudest -> produce

**eng_18.wav** (WER 0.014; S=1 D=0 I=0)
- substitusi: tasks -> class

Substitusi paling sering: detail->of (1x), to->i (1x), tasks->taxed (1x), written->rightened (1x), ai->i (1x), used->use (1x), codebert->codebird (1x), stylometric->metric (1x)
Penghapusan paling sering: -
Penyisipan paling sering: the (2x), at (1x), engineering (1x), and (1x), i'm (1x), in (1x), field (1x), detailed (1x)

## id / baseline

**indo_05.wav** (WER 0.033; S=1 D=1 I=0)
- substitusi: kelompok -> lompok
- hilang (deletion): baik

**indo_06.wav** (WER 0.046; S=2 D=0 I=1)
- substitusi: diterapkan -> terapkan; kesempatan -> sempat
- tambahan (insertion): di

**indo_16.wav** (WER 0.058; S=3 D=1 I=0)
- substitusi: kelompok -> lompok; soal -> seolah; terlebih -> ternyata
- hilang (deletion): dahulu

**indo_17.wav** (WER 0.029; S=1 D=1 I=0)
- substitusi: membela -> membeladiri
- hilang (deletion): diri

**indo_20.wav** (WER 0.048; S=2 D=0 I=1)
- substitusi: berolahraga -> raga; membantu -> membuat
- tambahan (insertion): berolah

Substitusi paling sering: kelompok->lompok (2x), diterapkan->terapkan (1x), kesempatan->sempat (1x), soal->seolah (1x), terlebih->ternyata (1x), membela->membeladiri (1x), berolahraga->raga (1x), membantu->membuat (1x)
Penghapusan paling sering: baik (1x), dahulu (1x), diri (1x)
Penyisipan paling sering: di (1x), berolah (1x)

## id / noise_10db

**indo_05.wav** (WER 0.066; S=4 D=0 I=0)
- substitusi: kelompok -> rompok; sesuai -> ekolat; menghasilkan -> menghajikan; baik -> berbeda

**indo_06.wav** (WER 0.092; S=5 D=1 I=0)
- substitusi: ingin -> ini; mengembangkan -> membangun; kuliah -> kurya; memahami -> memahani; dalam -> di
- hilang (deletion): ini

**indo_16.wav** (WER 0.087; S=6 D=0 I=0)
- substitusi: suatu -> 1; kelompok -> wampok; terlebih -> terlalu; dahulu -> penting; ide -> ideal; bersama -> pertama

**indo_17.wav** (WER 0.086; S=6 D=0 I=0)
- substitusi: tercepat -> percepat; membela -> ngumbila; poin -> point; poin -> point; terlihat -> terwihat; masukan -> masukkan

**indo_20.wav** (WER 0.145; S=7 D=0 I=2)
- substitusi: luar -> ruar; berolahraga -> raga; beristirahat -> raha; keseimbangan -> kefeimbangan; membantu -> membuat; disiplin -> disiprin; kreatif -> kerapis
- tambahan (insertion): berolah, beristi

Substitusi paling sering: poin->point (2x), kelompok->rompok (1x), sesuai->ekolat (1x), menghasilkan->menghajikan (1x), baik->berbeda (1x), ingin->ini (1x), mengembangkan->membangun (1x), kuliah->kurya (1x)
Penghapusan paling sering: ini (1x)
Penyisipan paling sering: berolah (1x), beristi (1x)

## id / speed_1.25

**indo_05.wav** (WER 0.016; S=1 D=0 I=0)
- substitusi: menghasilkan -> menghacakan

**indo_06.wav** (WER 0.015; S=1 D=0 I=0)
- substitusi: mengembangkan -> membangun

**indo_16.wav** (WER 0.072; S=4 D=0 I=1)
- substitusi: suatu -> satu; kelompok -> lompok; soal -> seolah; membahas -> bahas
- tambahan (insertion): membah

**indo_17.wav** (WER 0.057; S=3 D=1 I=0)
- substitusi: menerima -> mengerima; membela -> membeladiri; masukan -> masukkan
- hilang (deletion): diri

**indo_20.wav** (WER 0.048; S=2 D=0 I=1)
- substitusi: berolahraga -> raja; membantu -> membuat
- tambahan (insertion): berolah

Substitusi paling sering: menghasilkan->menghacakan (1x), mengembangkan->membangun (1x), suatu->satu (1x), kelompok->lompok (1x), soal->seolah (1x), membahas->bahas (1x), menerima->mengerima (1x), membela->membeladiri (1x)
Penghapusan paling sering: diri (1x)
Penyisipan paling sering: membah (1x), berolah (1x)
