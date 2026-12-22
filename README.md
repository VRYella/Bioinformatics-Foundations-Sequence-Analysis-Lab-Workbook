# 25BT2210 — Virtual Bioinformatics Lab

A colorful Streamlit virtual laboratory for **BIOINFORMATICS FOUNDATIONS & SEQUENCE ANALYSIS (25BT2210)**, AY 2026–27. The experiment sequence and teaching content are based on the supplied 25BT2210 Lab Workbook.

## Included

- All **13 workbook sessions**, with aim, learning outcomes, theory, procedures, pre-lab questions, post-lab tasks and viva questions.
- Editable Python workspace with starter code, execution output and guided coding challenges.
- Digital lab record for student details, results, analysis, inference and conclusion.
- Markdown download of each completed experiment record.
- Ten six-option MCQs per experiment, automatic scoring, answer review, retry and encouraging feedback.
- Beginner-friendly line-by-line code walkthroughs, result visualisations, historical milestone popovers and random science jokes.
- Direct links to external resources including NCBI BLAST, UniProt, Clustal Omega, MUSCLE, Jalview, InterPro/Pfam, MEGA, FigTree, iTOL, AlphaFold Server and PyMOL.
- Original workbook PDF retained in `assets/`.
- Example FASTA datasets in `examples/`.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (normally http://localhost:8501).

## Deploy from GitHub to Streamlit Community Cloud

1. Create a new GitHub repository, for example `25BT2210-virtual-bioinformatics-lab`.
2. Upload the contents of this folder to the repository root (do not upload the parent ZIP as the only repository file).
3. Sign in to https://share.streamlit.io/ and choose **New app**.
4. Select the repository, branch and `app.py` as the main file.
5. Deploy. Streamlit Cloud installs packages from `requirements.txt`.
6. After deployment, open the public app URL and test all 13 sessions, the code editor, and record downloads.

## Project structure

```text
25BT2210_Virtual_Bioinformatics_Lab/
├── app.py
├── lab_content.py
├── starter_codes.json
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
│   └── 25BT2210_Lab_Workbook_Final.pdf
└── examples/
    ├── beta_globin_practice_cds.fasta
    ├── toy_proteins.fasta
    ├── toy_alignment.fasta
    └── toy_coi_sequences.fasta
```

## Important implementation notes

- External web tools are launched through links; this app does not claim to execute NCBI, MEGA, HMMER, Jalview, AlphaFold or PyMOL inside the Streamlit process.
- The editor uses a conservative AST/import allowlist, but this is **not a hardened security sandbox**. Do not expose a public deployment to untrusted users without replacing the execution layer with an isolated container/service. Never paste credentials or sensitive data.
- Lab records and code state are held in the current Streamlit session. Students should download each Markdown record before leaving the session. Persistent accounts, grading, faculty dashboards and a shared database are not included.
- The example COI and toy protein files are explicitly labelled practice/synthetic data. Do not use them to make biological claims.
- Sequence retrieval and remote database searches depend on external service availability and the student's network connection.

## Course and source

Course: **25BT2210 — Bioinformatics Foundations & Sequence Analysis**  
Institution: **Koneru Lakshmaiah Education Foundation**  
Academic year: **2026–27**

The source workbook PDF is bundled in `assets/25BT2210_Lab_Workbook_Final.pdf`.


## Scientific results interpretation engine

The Results & Notebook tab includes an experiment-specific interpretation panel for all 13 practicals. Students can use the latest Python output or paste actual output from external services and desktop tools (including NCBI BLAST, Clustal Omega, HMMER/Pfam, MEGA, AlphaFold and PyMOL). The engine separates detected observations, scientific meaning, interpretation caveats and recommended next checks. It does not invent missing scores, hits, tree topologies or structural confidence values. For external workflows, students must paste the actual result text and retain database/software versions and analysis parameters.


## Interactive alignment comparison (Experiments 02–05)

The **Compare Alignments** tab provides a before-and-after teaching workspace. Students can enter two DNA or protein sequences, configure a baseline alignment and a modified alignment, and compare global/local mode, DNA match/mismatch scores, affine gap-open and gap-extension penalties, and (for protein experiments) BLOSUM/PAM substitution matrices.

The workspace reports alignment score, percentage identity, gap columns, gap percentage and sequence coverage, displays both alignments side by side, and explains how changed parameters may alter the computational optimum and interpretation. It also warns students when higher identity is accompanied by lower coverage. Raw scores from different substitution matrices or alignment modes are explicitly not treated as directly comparable. A JSON comparison report can be downloaded.

For a controlled practical, students should change one parameter at a time while keeping sequences and all other settings fixed. The comparison is a teaching aid; biological conclusions still require sequence provenance, appropriate evolutionary context and inspection of conserved motifs/domains.


## Experiment 1: Linux and Python foundations

Experiment 1 now includes a browser-based, safe Linux shell simulator and a guided Python learning workspace.

### Linux shell simulator
Students can practise `pwd`, `ls`, `cd`, `mkdir`, `touch`, `cat`, `head`, `tail`, `grep`, `wc`, `cp`, `mv`, `man`, `chmod`, simple pipes (`|`) and output redirection (`>`). Commands operate only on an in-memory virtual file system. They do not execute arbitrary shell commands or modify the Streamlit host.

### Python learning workspace
Seven editable lessons cover:
1. First program and comments
2. Variables and data types
3. Strings, lists and indexing
4. Conditions and loops
5. Functions
6. Biopython `Seq` objects
7. Reading a FASTA record with Biopython

The additions are implemented in the existing `app.py`; no new runtime dependency or application module is required.


## Teaching approach and student level

The interface is designed for second-year B.Tech Biotechnology undergraduates who may have limited prior exposure to molecular biology, Linux or programming. Experiment 1 begins with plain-language explanations of DNA, genes, proteins, sequences, databases, files, programming and Linux before moving into practical exercises. Students are encouraged to copy, run, change and rerun examples. The application uses a full-width layout, colourful learning cards and clear beginner-oriented instructions.


## Deployment fix: duplicate checklist widget keys

The self-review checklist now assigns each checkbox a stable key based on the experiment number and checklist position (`self_review_<experiment>_<index>`). This prevents collisions when checklist labels share the same first characters and keeps each experiment's checklist state separate.


## Final presentation update: four-option viva and playful visual learning

- Every experiment's viva challenge contains 10 MCQs with exactly four answer choices.
- Students receive marks out of 10, percentage, correct-answer count, feedback and an answer-by-answer review.
- The quiz includes retry support, encouraging feedback and a rotating science joke.
- A lightweight inline SVG DNA mascot and colourful quiz cards provide cartoon-style visual interest without adding image dependencies or external assets.
- The existing experiment navigation, content modules, application structure and scientific practicals are retained.


## Bioinformatics Game Zone

The sidebar includes a dedicated **Game Zone** with six interactive, beginner-friendly activities:

- **Genome Treasure Hunt:** a five-stage clue-based mission covering FASTA headers, Linux file reading, start codons, mRNA and translation.
- **DNA Detective:** calculate sequence length and GC content and inspect a start-codon motif.
- **Codon Decoder:** decode selected mRNA codons using the standard genetic code.
- **Motif Hunter:** locate exact sequence motifs using 1-based coordinates.
- **Alignment Arena:** calculate a simple match/mismatch score for a pre-aligned pair.
- **Linux Escape Room:** practise safe virtual-terminal commands on the included teaching FASTA file.

Challenges provide hints and immediate explanations. XP and badges are held in the active Streamlit session only; this release does not implement permanent accounts, cross-device progress or a leaderboard. The game activities are teaching exercises and should not be interpreted as substitutes for full biological analyses.


## Creative Learning Studio and Learn Hub

The platform now includes two additional learning spaces:

### Learn Hub
- Beginner-friendly introductions to DNA, complementary base pairing, the central dogma, sequence analysis and bioinformatics.
- Cartoon-style illustrated course landing artwork and friendly learning prompts.

### Creative Studio
- **Build-a-DNA:** enter DNA and inspect the complementary strand, base composition and GC content.
- **Central Dogma Simulator:** convert a coding-strand DNA sequence to mRNA and translate a selected reading frame with the standard genetic code.
- **Mutation Lab:** introduce a single-nucleotide substitution and inspect the sequence change.
- **Sequence Puzzle Builder:** reconstruct a short sequence from fragments.
- **Design-a-Gene:** check simple hypothetical ORF constraints (start codon, triplet length, terminal stop and internal in-frame stops).
- **Mini Investigation:** compare GC content in two user-entered sequences and record an observation and interpretation.

The interface uses CSS motion effects, colorful base cards, playful messages and a generated cartoon-style dashboard illustration. The simulations are simplified teaching models; they do not predict gene expression, protein folding or biological function.
