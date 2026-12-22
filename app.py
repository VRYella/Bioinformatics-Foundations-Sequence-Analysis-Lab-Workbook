import streamlit as st
import json, io, contextlib, ast, textwrap, datetime
from pathlib import Path
from lab_content import EXPERIMENTS

st.set_page_config(page_title="Virtual Bioinformatics Lab | 25BT2210", page_icon="🧬", layout="wide")
ROOT = Path(__file__).parent
STARTERS = json.loads((ROOT / "starter_codes.json").read_text(encoding="utf-8"))

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root {--ink:#172554;--muted:#53627d;--cyan:#06b6d4;--blue:#2563eb;--violet:#7c3aed;--mint:#10b981;--paper:#f4f7ff;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:linear-gradient(135deg,#f5f8ff 0%,#eef6ff 50%,#f7f2ff 100%);color:var(--ink)}
.block-container{max-width:1440px;padding-top:1.4rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;color:#14244a}
.hero{padding:2.2rem 2.4rem;border-radius:26px;color:white;background:linear-gradient(115deg,#142b70,#2563eb 48%,#7c3aed);box-shadow:0 18px 45px #1e40af25;margin-bottom:1.2rem}
.hero h1{color:white;font-size:2.45rem;line-height:1.12;margin:.25rem 0}
.hero p{color:#e3ecff;font-size:1.05rem;max-width:850px}
.eyebrow{font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:.72rem;color:#a5f3fc}
.stat{background:white;border:1px solid #dce6fb;border-radius:18px;padding:1rem 1.1rem;box-shadow:0 6px 20px #1e3a8a0b}
.stat strong{display:block;font-size:1.75rem;color:#1d4ed8;font-family:'Space Grotesk'}
.stat span{font-size:.82rem;color:#64748b}
.panel{background:#fff;border:1px solid #dce6fb;border-radius:18px;padding:1.15rem 1.3rem;margin:.55rem 0;box-shadow:0 5px 18px #1e3a8a08}
.tag{display:inline-block;padding:.25rem .65rem;border-radius:999px;background:#e0f2fe;color:#075985;font-size:.75rem;font-weight:700;margin:.12rem .18rem .12rem 0}
.step{border-left:4px solid #38bdf8;padding:.15rem .8rem;margin:.6rem 0;background:#f8fbff;border-radius:0 10px 10px 0}
.smallmuted{color:#64748b;font-size:.88rem}
div[data-testid="stSidebar"]{background:linear-gradient(180deg,#10265f,#172554 65%,#312e81)}
div[data-testid="stSidebar"] *{color:#f8fbff}
div[data-testid="stSidebar"] .stRadio label{padding:.25rem 0}
.stButton>button{border-radius:12px;border:0;background:linear-gradient(100deg,#2563eb,#7c3aed);color:white;font-weight:700;padding:.55rem 1rem}
.stDownloadButton>button{border-radius:12px;border:1px solid #c7d2fe;background:#eef2ff;color:#273c83;font-weight:700}
div[data-testid="stCode"]{border-radius:14px}
[data-testid="stMetric"]{background:white;border:1px solid #dce6fb;padding:12px;border-radius:14px}
</style>
""", unsafe_allow_html=True)

def run_student_code(source):
    """Educational code runner with a conservative AST/import allowlist."""
    tree = ast.parse(source)
    blocked_names = {"eval","exec","compile","open","input","breakpoint","__import__"}
    allowed_roots = {"Bio","math","random","statistics","collections","itertools","re","json","csv","numpy","pandas"}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Global, ast.Nonlocal, ast.Lambda)):
            raise ValueError("This runner does not permit global/nonlocal declarations or lambda expressions.")
        if isinstance(node, ast.Name) and node.id in blocked_names:
            raise ValueError(f"Use of {node.id!r} is disabled in the hosted classroom runner.")
        if isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            raise ValueError("Dunder attribute access is disabled.")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name.split(".")[0] for a in node.names] if isinstance(node, ast.Import) else [(node.module or "").split(".")[0]]
            if any(n not in allowed_roots for n in names):
                raise ValueError("Import not allowed. Available: Biopython, math, random, statistics, collections, itertools, re, json, csv, numpy and pandas.")
    safe_builtins = {k:getattr(__builtins__,k) for k in ["abs","all","any","bool","dict","enumerate","float","int","len","list","max","min","print","range","round","set","sorted","str","sum","tuple","zip","map","filter","Exception","ValueError","RuntimeError"]} if not isinstance(__builtins__,dict) else {k:__builtins__[k] for k in ["abs","all","any","bool","dict","enumerate","float","int","len","list","max","min","print","range","round","set","sorted","str","sum","tuple","zip","map","filter","Exception","ValueError","RuntimeError"]}
    safe_builtins["__import__"] = __import__
    scope = {"__builtins__":safe_builtins}
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(tree, "<student-editor>", "exec"), scope, scope)
    return out.getvalue() or "Code executed successfully (no text output)."

def make_report(exp, student, sid, date, answers):
    lines=[f"# 25BT2210 Virtual Lab Record — Experiment {exp['number']:02d}",f"**Title:** {exp['title']}",f"**Student:** {student or 'Not entered'}  ",f"**Student ID:** {sid or 'Not entered'}  ",f"**Date:** {date}", "", "## Aim",exp["aim"],"","## Procedure"]
    lines += [f"{i}. {v}" for i,v in enumerate(exp["procedure"],1)]
    for k,label in [("prelab","Pre-lab"),("analysis","Analysis and inference"),("conclusion","Conclusion"),("postlab","Post-lab")]:
        lines += ["",f"## {label}",answers.get(k,"")]
    lines += ["","## Code submitted","```python",answers.get("code",""),"```",""]
    return "\n".join(lines)

with st.sidebar:
    st.markdown("## 🧬 Virtual Bioinformatics Lab")
    st.caption("25BT2210 · 2026–27 · KLEF")
    page = st.radio("LAB NAVIGATION",["🏠 Lab Home"]+[f"🧪 {e['number']:02d} · {e['title']}" for e in EXPERIMENTS]+["📘 Workbook & Help"],label_visibility="collapsed",key="nav_page")
    st.markdown("---")
    st.markdown("**Learning pathway**")
    st.caption("Understand → Practise → Code → Interpret → Record")
    st.markdown('<div class="tag">13 experiments</div><div class="tag">Editable Python</div><div class="tag">Virtual notebook</div>',unsafe_allow_html=True)

if page == "🏠 Lab Home":
    st.markdown("""<div class="hero"><div class="eyebrow">Koneru Lakshmaiah Education Foundation · 25BT2210</div>
    <h1>Virtual Bioinformatics Lab</h1><p>Explore sequence analysis through guided experiments, editable code, interactive practice, external bioinformatics tools and a digital lab notebook.</p></div>""",unsafe_allow_html=True)
    c=st.columns(4)
    for col,num,label in zip(c,["13","04","05","01"],["Workbook experiments","Core sequence-analysis blocks","Phylogeny & structure sessions","Integrated course workspace"]):
        col.markdown(f'<div class="stat"><strong>{num}</strong><span>{label}</span></div>',unsafe_allow_html=True)
    st.markdown("### Choose your experiment")
    st.write("Every session follows the laboratory workbook structure: aim, learning outcomes, theory, procedure, coding/practical activity, results, analysis, conclusion and viva preparation.")
    cols=st.columns(3)
    for i,e in enumerate(EXPERIMENTS):
        with cols[i%3]:
            st.markdown(f"""<div class="panel"><div class="tag">SESSION {e['number']:02d}</div><h4>{e['title']}</h4><p class="smallmuted">{e['aim']}</p></div>""",unsafe_allow_html=True)
    st.markdown("### How to use the virtual lab")
    st.markdown("""<div class="panel"><b>1 · Prepare</b> Read the aim, outcomes, theory and pre-lab prompts.<br><br><b>2 · Perform</b> Follow the numbered procedure and use the supplied data or your own sequences.<br><br><b>3 · Code</b> Edit the starter program, run it and inspect the output. Try parameter changes and document what changes.<br><br><b>4 · Interpret</b> Complete the analysis, inference and conclusion sections. Use the viva questions to check understanding.<br><br><b>5 · Submit</b> Download a Markdown lab record containing your entries and code.</div>""",unsafe_allow_html=True)
    st.info("The workbook PDF is included in the repository under assets/ and is available from the Workbook & Help page.")
elif page == "📘 Workbook & Help":
    st.markdown('<div class="hero"><div class="eyebrow">Course reference</div><h1>Workbook & Help Centre</h1><p>Original laboratory workbook, software guidance and practical notes.</p></div>',unsafe_allow_html=True)
    pdf=ROOT/"assets"/"25BT2210_Lab_Workbook_Final.pdf"
    st.download_button("⬇ Download original 25BT2210 lab workbook (PDF)",pdf.read_bytes(),file_name=pdf.name,mime="application/pdf")
    st.markdown("### Platform notes")
    st.markdown("""
- **Browser-based activities:** NCBI BLAST, UniProt, Clustal Omega, InterPro/Pfam, AlphaFold Server and iTOL are accessed through their official web interfaces.
- **Local desktop activities:** MEGA, FigTree, Jalview, HMMER and PyMOL may need local installation. The app provides the practical workflow and command examples; it does not pretend to run those external applications inside Streamlit.
- **Editable code:** Python starter programs are provided for algorithmic exercises. Students can modify code and run it in the classroom editor.
- **Reproducibility:** Record sequence accession/version, organism, database, software version, parameters and date of access.
- **Safety:** The hosted editor restricts several Python operations and imports, but it is an educational convenience rather than a security boundary. Do not paste credentials, private data or destructive code.
""")
    st.markdown("### Useful external resources")
    links=[("NCBI BLAST","https://blast.ncbi.nlm.nih.gov/Blast.cgi"),("UniProt","https://www.uniprot.org/"),("Clustal Omega","https://www.ebi.ac.uk/Tools/msa/clustalo/"),("MUSCLE","https://www.ebi.ac.uk/Tools/msa/muscle/"),("Jalview","https://www.jalview.org/"),("InterPro","https://www.ebi.ac.uk/interpro/"),("MEGA","https://www.megasoftware.net/"),("FigTree","https://github.com/rambaut/figtree"),("iTOL","https://itol.embl.de/"),("AlphaFold Server","https://alphafoldserver.com/"),("PyMOL","https://pymol.org/")]
    for name,url in links: st.markdown(f"- [{name}]({url})")

elif page.startswith("🧪 "):
    exp=next(e for e in EXPERIMENTS if page.startswith(f"🧪 {e['number']:02d}"))




    n=exp["number"]
    st.markdown(f"""<div class="hero"><div class="eyebrow">Session {n:02d} · 25BT2210 · Virtual practical</div><h1>{exp['title']}</h1><p>{exp['aim']}</p></div>""",unsafe_allow_html=True)
    st.markdown(" ".join(f'<span class="tag">{x}</span>' for x in exp["materials"].split(";")),unsafe_allow_html=True)
    tabs=st.tabs(["📖 Concept & Aim","🧭 Procedure","💻 Code Lab","🧪 Results & Notebook","🎓 Viva & Review"])
    with tabs[0]:
        a,b=st.columns([1.15,1])
        with a:
            st.markdown("### Aim / Objective"); st.write(exp["aim"])
            st.markdown("### Learning outcomes")
            for x in exp["outcomes"]: st.markdown(f"- {x}")
        with b:
            st.markdown("### Theory / Background")
            st.markdown(f'<div class="panel">{exp["theory"]}</div>',unsafe_allow_html=True)
        st.markdown("### Practical context")
        st.info(exp["notes"])
        st.markdown("### Pre-lab questions")
        for i,q in enumerate(exp["prelab"],1):
            st.markdown(f"**{i}. {q}**")
    with tabs[1]:
        st.markdown("### In-lab procedure")
        for i,s in enumerate(exp["procedure"],1):
            st.markdown(f'<div class="step"><b>Step {i}</b><br>{s}</div>',unsafe_allow_html=True)
        st.markdown("### Workflow guidance")
        st.write(exp["workflow"])
        st.markdown("### Practical resources")
        resource_map={1:[("NCBI","https://www.ncbi.nlm.nih.gov/"),("UniProt","https://www.uniprot.org/")],
        6:[("NCBI BLAST","https://blast.ncbi.nlm.nih.gov/Blast.cgi")],7:[("NCBI BLAST","https://blast.ncbi.nlm.nih.gov/Blast.cgi")],
        8:[("Clustal Omega","https://www.ebi.ac.uk/Tools/msa/clustalo/")],9:[("MUSCLE","https://www.ebi.ac.uk/Tools/msa/muscle/"),("Jalview","https://www.jalview.org/")],
        10:[("InterPro / Pfam","https://www.ebi.ac.uk/interpro/")],11:[("MEGA","https://www.megasoftware.net/")],
        12:[("FigTree","https://github.com/rambaut/figtree"),("iTOL","https://itol.embl.de/")],
        13:[("AlphaFold Server","https://alphafoldserver.com/"),("PyMOL","https://pymol.org/"),("PDB","https://www.rcsb.org/")]}
        for label,url in resource_map.get(n,[]): st.markdown(f"- [{label}]({url})")
    with tabs[2]:
        st.markdown("### Editable programming workspace")
        st.caption("Start with the workbook-aligned example, then modify the sequence, scoring parameters, data or analysis as instructed.")
        code_key=f"code_{n}"
        if code_key not in st.session_state: st.session_state[code_key]=STARTERS[str(n)]
        left,right=st.columns([1.4,1])
        with left:
            st.text_area("Python editor — edit this code",key=code_key,height=420)
            run=st.button("▶ Run my code",key=f"run_{n}")
        with right:
            st.markdown("#### Coding challenges")
            challenges=[
            ["Change the accession and inspect a second protein record.","Calculate amino-acid composition.","Save and parse a multi-FASTA file."],
            ["Change match/mismatch/gap scores.","Display all tied traceback directions.","Implement end-gap-free alignment."],
            ["Compare linear and affine gaps.","Change local/global mode.","Report the aligned subsequence coordinates."],
            ["Replace the test sequences with HBA/HBB.","Compare BLOSUM62 and PAM250 substitution entries.","Report identity and gaps."],
            ["Run the parameter grid for both pairs.","Plot identity versus gap-opening penalty.","Perform a reproducible shuffle test."],
            ["Change the database and scoring matrix.","Compare query coverage and identity.","Explain why homology is not a percentage."],
            ["Translate all six reading frames.","Compare blastn and blastx use cases.","Track PSI-BLAST iterations and profile drift."],
            ["Add more homologous sequences.","Calculate fully conserved columns.","Compare guide-tree and alignment outputs."],
            ["Compare two aligner outputs.","Map alignment columns to ungapped residue positions.","Identify conserved residues."],
            ["Build a profile HMM.","Compare hmmsearch and hmmscan.","Interpret domain coordinates and E-values."],
            ["Add 10–20 COI sequences.","Compare NJ and ML methods.","Check codon alignment and genetic code."],
            ["Resample columns with replacement.","Compare bootstrap support across methods.","Export and annotate Newick trees."],
            ["Translate a coding sequence.","Inspect pLDDT/PAE and model confidence.","Compare predicted and experimental structures using RMSD."]]
            for item in challenges[n-1]: st.markdown(f"- {item}")
            st.warning("Run only code you understand. The hosted runner has an import/AST allowlist, but it is not a hardened multi-user execution sandbox.")
        if run:
            try:
                output=run_student_code(st.session_state[code_key])
                st.success("Execution finished")
                st.code(output,language="text")
                st.session_state[f"output_{n}"]=output
            except Exception as exc:
                st.error(f"{type(exc).__name__}: {exc}")
        if f"output_{n}" in st.session_state:
            with st.expander("Latest program output",expanded=False): st.code(st.session_state[f"output_{n}"],language="text")
    with tabs[3]:
        st.markdown("### Digital laboratory record")
        st.caption("Enter your own observations. The app does not invent experimental results.")
        with st.form(f"record_{n}"):
            student=st.text_input("Student name",key=f"student_{n}")
            sid=st.text_input("Student ID / Roll number",key=f"sid_{n}")
            date=st.date_input("Date of experiment",value=datetime.date.today(),key=f"date_{n}")
            pre=st.text_area("Pre-lab responses",height=120,key=f"pre_{n}",placeholder="Write your answers...")
            results=st.text_area("Data and results — paste tables, measurements or observations",height=160,key=f"results_{n}")
            analysis=st.text_area("Analysis and inference",height=140,key=f"analysis_{n}")
            conclusion=st.text_area("Conclusion",height=100,key=f"conclusion_{n}")
            post=st.text_area("Post-lab responses",height=120,key=f"post_{n}")
            code=st.text_area("Final code submitted",value=st.session_state.get(f"code_{n}",STARTERS[str(n)]),height=180,key=f"finalcode_{n}")
            submitted=st.form_submit_button("Save this record in the current session")
        if submitted:
            st.session_state[f"recorddata_{n}"]={"student":student,"sid":sid,"date":str(date),"prelab":pre,"results":results,"analysis":analysis,"conclusion":conclusion,"postlab":post,"code":code}
            st.success("Record saved in this browser session. Download it before closing or refreshing the app.")
        data=st.session_state.get(f"recorddata_{n}",{})
        if data:
            report=make_report(exp,data.get("student"),data.get("sid"),data.get("date"),{"prelab":data.get("prelab"),"analysis":data.get("analysis"),"conclusion":data.get("conclusion"),"postlab":data.get("postlab"),"code":data.get("code")})
            report += "\n## Data and results\n"+data.get("results","")
            st.download_button("⬇ Download experiment record (.md)",report,file_name=f"25BT2210_Exp{n:02d}_LabRecord.md",mime="text/markdown")
            st.markdown("#### Saved record preview")
            st.markdown(report[:5000])
        else:
            st.info("Complete the record and click Save. Session data is not a permanent student account or cloud database.")
    with tabs[4]:
        st.markdown("### Sample viva questions")
        for i,q in enumerate(exp["viva"],1):
            with st.expander(f"Viva {i:02d} · {q}"):
                st.text_area("Your answer",key=f"viva_{n}_{i}",height=80,placeholder="Explain in your own words...")
        st.markdown("### Post-lab / extension questions")
        for i,q in enumerate(exp["postlab"],1): st.markdown(f"**{i}.** {q}")
        st.markdown("### Self-review checklist")
        for item in ["I can explain the objective and underlying principle.","I completed the practical procedure and recorded parameters.","I modified and ran the code or completed the external tool activity.","I interpreted the results without overstating the evidence.","I can answer the viva questions."]:
            st.checkbox(item,key=f"check_{n}_{item[:8]}")
        st.caption("Use the workbook's evaluator section and viva-voce process for formal assessment.")
