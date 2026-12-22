# 25BT2210 — Virtual Bioinformatics Lab

A colorful Streamlit virtual laboratory for **BIOINFORMATICS FOUNDATIONS & SEQUENCE ANALYSIS (25BT2210)**, AY 2026–27. The experiment sequence and teaching content are based on the supplied 25BT2210 Lab Workbook.

## Included

- All **13 workbook sessions**, with aim, learning outcomes, theory, procedures, pre-lab questions, post-lab tasks and viva questions.
- Editable Python workspace with starter code, execution output and guided coding challenges.
- Digital lab record for student details, results, analysis, inference and conclusion.
- Markdown download of each completed experiment record.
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
