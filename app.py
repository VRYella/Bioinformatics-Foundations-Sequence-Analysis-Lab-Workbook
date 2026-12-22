import streamlit as st
import json, io, contextlib, ast, textwrap, datetime, random, re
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
.block-container{max-width:100%;width:100%;padding:1.1rem clamp(1rem,2.2vw,2.8rem) 3rem}
[data-testid="stAppViewBlockContainer"]{max-width:100%;padding-left:clamp(1rem,2vw,2.5rem);padding-right:clamp(1rem,2vw,2.5rem)}
div[data-testid="stSidebar"]{min-width:285px}
div[data-testid="stSidebar"]>div{padding-top:1.2rem}
.stTabs [data-baseweb="tab-list"]{gap:.45rem;flex-wrap:wrap}
.stTabs [data-baseweb="tab"]{background:#ffffffd9;border:1px solid #dbeafe;border-radius:13px 13px 0 0;padding:.65rem 1rem}
.stTabs [aria-selected="true"]{background:linear-gradient(100deg,#dbeafe,#ede9fe)!important;color:#312e81!important}
.stButton>button{min-height:2.7rem}
div[data-testid="stVerticalBlockBorderWrapper"]{border-radius:18px}
.student-note{background:linear-gradient(115deg,#ecfeff,#eff6ff 52%,#f5f3ff);border:1px solid #bae6fd;border-radius:20px;padding:1.25rem 1.4rem;margin:.7rem 0 1rem}
.student-note h3{margin:.1rem 0 .45rem;color:#1e3a8a}
.student-chip{display:inline-block;background:#fff;border:1px solid #c4b5fd;color:#5b21b6;border-radius:999px;padding:.22rem .65rem;margin:.2rem;font-size:.82rem;font-weight:700}
.lesson-card{background:linear-gradient(135deg,#fff,#f0f9ff);border:1px solid #bae6fd;border-radius:16px;padding:1rem;margin:.45rem 0}
.terminal-hint{background:#111827;color:#a7f3d0;border-radius:12px;padding:.8rem 1rem;font-family:'IBM Plex Mono',monospace}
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

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=DM+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;letter-spacing:.005em}
h1,h2,h3,h4{font-family:'Manrope',sans-serif;letter-spacing:-.025em}
p,li,label{line-height:1.62}
pre,code,[data-testid="stCode"]{font-family:'IBM Plex Mono',monospace!important}
.stTabs [data-baseweb="tab"]{font-family:'Manrope',sans-serif;font-weight:700}
.quiz-card{background:linear-gradient(120deg,#eff6ff,#f5f3ff);border:1px solid #c7d2fe;border-radius:16px;padding:1rem;margin:.55rem 0}
.joke-card{background:linear-gradient(120deg,#fff7ed,#fdf2f8);border:1px solid #fed7aa;border-radius:16px;padding:1rem}


.quiz-hero{display:flex;align-items:center;gap:1.25rem;background:linear-gradient(115deg,#fdf4ff,#eff6ff 55%,#ecfeff);border:1px solid #c4b5fd;border-radius:22px;padding:1.1rem 1.35rem;margin:.5rem 0 1.1rem;box-shadow:0 8px 24px #4338ca10}
.quiz-hero h3{margin:.1rem 0 .25rem;color:#312e81}
.quiz-hero p{margin:.15rem 0;color:#475569}
.quiz-mascot{width:150px;min-width:110px;display:flex;align-items:center;justify-content:center}
.quiz-mascot svg{width:100%;max-width:145px;height:auto}
.quiz-card{background:linear-gradient(110deg,#fff,#f5f3ff);border:1px solid #c4b5fd;border-left:5px solid #8b5cf6;border-radius:16px;padding:1rem 1.15rem;margin:1rem 0 .35rem;box-shadow:0 5px 18px #312e8110}
.quiz-number{font-size:.72rem;letter-spacing:.12em;font-weight:800;color:#7c3aed;margin-bottom:.4rem}
.quiz-card b{font-size:1.03rem;color:#172554;line-height:1.55}
.joke-card{background:linear-gradient(100deg,#fff7ed,#fef3c7);border:1px solid #fcd34d;border-radius:15px;padding:.9rem 1rem;color:#78350f;margin-top:1rem}

/* Creative Studio: friendly, animated learning environment */
@keyframes floaty {0%,100%{transform:translateY(0) rotate(-1deg)}50%{transform:translateY(-7px) rotate(1deg)}}
@keyframes bobble {0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
@keyframes shimmer {0%{background-position:0% 50%}100%{background-position:200% 50%}}
@keyframes wiggle {0%,100%{transform:rotate(0)}25%{transform:rotate(-3deg)}75%{transform:rotate(3deg)}}
.cartoon-banner{background:linear-gradient(115deg,#e0f2fe,#f5d0fe,#fef3c7,#dcfce7);background-size:220% 220%;animation:shimmer 14s ease infinite;border:2px solid #c4b5fd;border-radius:24px;padding:1.2rem 1.4rem;margin:.6rem 0 1rem;box-shadow:0 10px 25px #7c3aed18}
.cartoon-banner h2{color:#3b0764;margin:.2rem 0}
.cartoon-banner p{color:#334155;margin:.2rem 0}
.learning-card{background:linear-gradient(145deg,#fff,#f5f3ff);border:1px solid #ddd6fe;border-radius:18px;padding:1rem;height:100%;box-shadow:0 6px 18px #4338ca0d}
.learning-emoji{font-size:2.2rem;display:inline-block;animation:floaty 3s ease-in-out infinite}
.speech-bubble{display:inline-block;background:#fff;border:2px solid #c4b5fd;border-radius:18px;padding:.65rem .9rem;color:#312e81;font-weight:700;box-shadow:3px 4px 0 #ddd6fe}
.base-chip{display:inline-block;border-radius:12px;padding:.55rem .8rem;margin:.2rem;font-weight:900;font-size:1.05rem;min-width:42px;text-align:center;box-shadow:0 3px 0 #00000018}
.base-A{background:#fef08a;color:#713f12}.base-T{background:#fbcfe8;color:#831843}.base-G{background:#bbf7d0;color:#14532d}.base-C{background:#bae6fd;color:#0c4a6e}.base-U{background:#ddd6fe;color:#4c1d95}
.fun-callout{border-radius:16px;background:linear-gradient(110deg,#fdf2f8,#eff6ff);border:1px solid #c4b5fd;padding:.85rem 1rem;margin:.6rem 0}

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



# ---------------- Experiment 1: safe classroom terminal ----------------
LINUX_HELP = {
    "pwd":"Print the current working directory.",
    "ls":"List files and folders. Try: ls -l or ls -lh",
    "cd":"Change directory. Examples: cd data, cd .., cd ~",
    "mkdir":"Create a directory. Example: mkdir results",
    "touch":"Create an empty file. Example: touch notes.txt",
    "cat":"Display a text file. Example: cat HBB_HUMAN.fasta",
    "head":"Show the first lines. Example: head -n 2 HBB_HUMAN.fasta",
    "tail":"Show the last lines. Example: tail -n 2 HBB_HUMAN.fasta",
    "grep":"Find matching text. Example: grep '>' HBB_HUMAN.fasta",
    "wc":"Count lines, words or characters. Example: wc -c HBB_HUMAN.fasta",
    "cp":"Copy a file. Example: cp input.fasta backup.fasta",
    "mv":"Rename or move a file. Example: mv notes.txt lab_notes.txt",
    "man":"Show help for a supported command. Example: man grep",
    "chmod":"Explain file permissions. This simulator does not change host permissions.",
    "clear":"Clear the simulated terminal output."
}
def init_virtual_shell():
    if "lab1_fs" not in st.session_state:
        st.session_state.lab1_fs={
            "/home/student":{"kind":"dir"},
            "/home/student/data":{"kind":"dir"},
            "/home/student/results":{"kind":"dir"},
            "/home/student/HBB_HUMAN.fasta":{"kind":"file","data":">sp|P68871|HBB_HUMAN Hemoglobin subunit beta OS=Homo sapiens\nMVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKY\n"},
            "/home/student/notes.txt":{"kind":"file","data":"Bioinformatics practical notes\nRecord accession versions and retrieval dates.\n"}
        }
    st.session_state.setdefault("lab1_cwd","/home/student")
    st.session_state.setdefault("lab1_terminal_history",[])
def _vpath(cwd,p):
    if p=="~":return "/home/student"
    raw=p if p.startswith("/") else cwd.rstrip("/")+"/"+p
    parts=[]
    for x in raw.split("/"):
        if x in ("","."):continue
        if x=="..":
            if parts:parts.pop()
        else:parts.append(x)
    return "/"+"/".join(parts)
def virtual_linux_command(line):
    init_virtual_shell()
    fs=st.session_state.lab1_fs;cwd=st.session_state.lab1_cwd;line=line.strip()
    if not line:return ""
    if "|" in line:
        chunks=[x.strip() for x in line.split("|")]
        result=virtual_linux_command(chunks[0])
        for stage in chunks[1:]:
            parts=__import__("shlex").split(stage)
            if not parts:continue
            cmd,args=parts[0],parts[1:]
            if cmd=="grep":
                pat=args[-1].strip("'\"") if args else ""
                result="\n".join(x for x in result.splitlines() if pat in x)
            elif cmd=="tr" and args and args[0] in ("-d","--delete"):
                chars=args[1].strip("'\"").replace("\\n","\n") if len(args)>1 else ""
                result="".join(c for c in result if c not in chars)
            elif cmd=="wc":
                mode=args[0] if args else "-l"
                result=str(len(result.splitlines()) if mode=="-l" else len(result.split()) if mode=="-w" else len(result))
            elif cmd=="sort":result="\n".join(sorted(result.splitlines()))
            elif cmd=="uniq":
                ls=result.splitlines();result="\n".join(x for i,x in enumerate(ls) if i==0 or x!=ls[i-1])
            else:return f"Unsupported pipe stage: {cmd}. Try grep, tr, wc, sort or uniq."
        return result
    redirect=None
    if ">" in line:
        line,redirect=line.split(">",1);line=line.strip();redirect=redirect.strip()
    try:parts=__import__("shlex").split(line)
    except ValueError as e:return f"Syntax error: {e}"
    if not parts:return ""
    cmd,args=parts[0],parts[1:]
    def target(p):return _vpath(cwd,p)
    out=""
    if cmd=="help":out="Available commands:\n"+"\n".join(f"{k:<9} {v}" for k,v in LINUX_HELP.items())+"\nPipes: cat file | grep pattern | wc -l\nRedirection: echo text > file"
    elif cmd=="pwd":out=cwd
    elif cmd=="ls":
        path=target(args[-1]) if args and not args[0].startswith("-") else cwd
        if path not in fs or fs[path]["kind"]!="dir":out=f"ls: cannot access '{path}': directory not found"
        else:
            children=sorted(k[len(path.rstrip("/"))+1:] for k in fs if k.startswith(path.rstrip("/")+"/") and "/" not in k[len(path.rstrip("/"))+1:])
            out="\n".join(children) if children else "(empty directory)"
            if "-l" in args or "-lh" in args:out="\n".join(("drwxr-xr-x  <DIR>  "+x if fs[path.rstrip("/")+"/"+x]["kind"]=="dir" else "-rw-r--r--  <FILE> "+x) for x in children) or "(empty directory)"
    elif cmd=="cd":
        dest=target(args[0]) if args else "/home/student"
        if dest in fs and fs[dest]["kind"]=="dir":st.session_state.lab1_cwd=dest;out=f"Directory changed to {dest}"
        else:out=f"cd: no such directory: {args[0] if args else dest}"
    elif cmd=="mkdir":
        for a in args:
            p=target(a)
            if p in fs:out+=f"mkdir: {a}: already exists\n"
            else:fs[p]={"kind":"dir"};out+=f"Created directory {a}\n"
    elif cmd=="touch":
        for a in args:fs.setdefault(target(a),{"kind":"file","data":""});out+=f"Created/updated timestamp: {a}\n"
    elif cmd in ("cat","head","tail"):
        if not args:out="Please provide a file name."
        else:
            p=target(args[-1])
            if p not in fs or fs[p]["kind"]!="file":out=f"{cmd}: {args[-1]}: file not found"
            else:
                data=fs[p]["data"]
                if cmd in ("head","tail"):
                    n=10
                    if "-n" in args:
                        try:n=int(args[args.index("-n")+1])
                        except Exception:pass
                    data="\n".join(data.splitlines()[:n] if cmd=="head" else data.splitlines()[-n:])
                out=data
    elif cmd=="echo":out=" ".join(args).strip("'\"")
    elif cmd=="grep":
        if len(args)<2:out="Usage: grep PATTERN FILE"
        else:
            p=target(args[-1]);pat=args[0].strip("'\"")
            out="\n".join(x for x in fs.get(p,{}).get("data","").splitlines() if pat in x)
    elif cmd=="wc":
        if not args:out="Usage: wc [-l|-w|-c] FILE"
        else:
            mode=args[0] if args[0].startswith("-") else "-l";data=fs.get(target(args[-1]),{}).get("data","")
            out=str(len(data.splitlines()) if mode=="-l" else len(data.split()) if mode=="-w" else len(data))
    elif cmd=="cp" and len(args)==2:
        src,dst=target(args[0]),target(args[1])
        if src not in fs or fs[src]["kind"]!="file":out="cp: source file not found"
        else:fs[dst]=dict(fs[src]);out=f"Copied {args[0]} to {args[1]}"
    elif cmd=="mv" and len(args)==2:
        src,dst=target(args[0]),target(args[1])
        if src not in fs:out="mv: source not found"
        else:fs[dst]=fs.pop(src);out=f"Moved/renamed {args[0]} to {args[1]}"
    elif cmd=="man":out=LINUX_HELP.get(args[0] if args else "", "No classroom manual entry. Try help.")
    elif cmd=="chmod":out="Permissions: r=read, w=write, x=execute; u=owner, g=group, o=others. Example: chmod u+x script.py. Host permissions are never changed."
    elif cmd=="python" and args and args[0] in ("--version","-V"):out="Python 3 classroom environment"
    elif cmd=="pip":out="Package installation is disabled in this shared terminal. Biopython is available in the Python workspace."
    elif cmd=="clear":st.session_state.lab1_terminal_history=[];return ""
    else:out=f"Command '{cmd}' is not available in this safe simulator. Type help."
    if redirect:
        fs[target(redirect)]={"kind":"file","data":out+"\n"};return f"Output redirected to {redirect}"
    return out
def render_experiment1_foundations():
    st.markdown("---")
    st.markdown("""
    <div class="student-note">
      <div class="eyebrow" style="color:#7c3aed">START HERE · ZERO EXPERIENCE NEEDED</div>
      <h3>🧬 Welcome to your first Bioinformatics practical!</h3>
      <p><b>Bioinformatics</b> simply means using computers to understand biological information.
      Think of DNA as a set of instructions written with four letters: A, T, G and C.
      A protein is a molecule made from amino acids. In this lab, you will learn how to find,
      read and analyse these biological sequences using a computer.</p>
      <span class="student-chip">👩‍💻 Learn by doing</span>
      <span class="student-chip">🐍 Beginner Python</span>
      <span class="student-chip">💻 Linux basics</span>
      <span class="student-chip">🔎 Find real biology data</span>
    </div>
    """,unsafe_allow_html=True)
    with st.expander("🌱 The 5-minute biology + computer basics (read this first)",expanded=True):
        st.markdown("""
        **1. What is DNA?** DNA is a molecule that stores biological instructions. It is written using four letters: A, T, G and C.

        **2. What is a gene?** A gene is a region of DNA that can contain instructions for making a functional product, often a protein.

        **3. What is a protein?** Proteins are chains made from amino acids. They do many jobs in cells, such as carrying oxygen or helping chemical reactions happen.

        **4. What is a sequence?** It is simply the order of letters. Example: `ATGCGTAA`.

        **5. What is a database?** It is an organised online collection of information. NCBI and UniProt are websites where scientists find DNA and protein records.

        **6. What is a file?** A file stores information on a computer. A folder keeps related files together.

        **7. What is programming?** Programming means giving a computer clear instructions. Python is one language used to write those instructions.

        **8. What is Linux?** Linux is an operating system. The terminal is a text-based way to give it commands. You do not need to memorise commands; practise and learn what each one does.
        """)
    st.info("💡 Learning tip: First read the short explanation, then copy the example, run it, change one thing and run it again. Errors are part of learning—not a reason to panic!")
    st.markdown("## 🖥️ Linux shell and console — guided practice")
    st.write("A safe browser-based Linux command simulator. Commands operate on a virtual classroom file system and never access the hosting server.")
    init_virtual_shell()
    st.markdown("A terminal is a text box where you type instructions. For example, `pwd` asks: “Which folder am I in?” and `ls` asks: “What is inside this folder?” Start with these two.")
    st.dataframe([{"Command":k,"In simple words":v} for k,v in LINUX_HELP.items()],use_container_width=True,hide_index=True)
    st.markdown("#### Try commands in the console")
    st.caption("Try `pwd`, `ls -lh`, `cd data`, `cd ..`, `mkdir practice`, `touch sample.txt`, `cat HBB_HUMAN.fasta`, `grep '>' HBB_HUMAN.fasta`, `cat HBB_HUMAN.fasta | grep '>' | wc -l`, or `man grep`.")
    with st.form("linux_console_form",clear_on_submit=True):
        command=st.text_input("student@bioinfo:~$",placeholder="Type a command, e.g. ls -lh")
        run=st.form_submit_button("▶ Execute command")
    if run and command.strip():
        st.session_state.lab1_terminal_history.append((command,virtual_linux_command(command)))
    for cmd,res in st.session_state.lab1_terminal_history[-12:]:
        st.code(f"$ {cmd}\n{res}",language="bash")
    st.markdown("**Command-line concepts**")
    st.markdown("- `.` current directory; `..` parent directory; `~` home directory.")
    st.markdown("- Absolute paths begin with `/`; relative paths start from the current directory.")
    st.markdown("- `>` redirects output to a file; `|` passes output to another command.")
    st.markdown("- `grep` searches patterns; `tr` transforms characters; `wc` counts lines, words or characters.")
    st.warning("Never run unfamiliar `sudo`, `rm -rf` or permission-changing commands on a real system. The simulator deliberately excludes destructive operations.")
    st.markdown("---")
    st.markdown("## 🐍 Python fundamentals for life sciences")
    st.markdown("Python is a way to tell the computer what to do. You do not need to know everything before starting. Choose a lesson, read the comments in the code, press **Run**, and then try changing a value.")
    st.markdown('<div class="lesson-card"><b>Quick example:</b> <code>print("Hello, bioinformatics!")</code><br/>The word <code>print</code> tells Python to display something on the screen. The text inside quotation marks is the message.</div>',unsafe_allow_html=True)
    py_topics={
      "1 · First program and comments":'''# A comment begins with # and is ignored by Python
print("Welcome to Bioinformatics!")
print("My first Python practical")''',
      "2 · Variables and data types":'''gene = "HBB"
sequence_length = 147
gc_fraction = 0.42
is_protein = True
print("Gene:", gene)
print("Length:", sequence_length)
print("GC fraction:", gc_fraction)
print("Protein sequence?", is_protein)
print(type(gene), type(sequence_length), type(gc_fraction))''',
      "3 · Strings, lists and indexing":'''sequence = "ATGCGTAA"
bases = ["A", "T", "G", "C"]
print("First base:", sequence[0])
print("Last base:", sequence[-1])
print("Length:", len(sequence))
print("First three bases:", sequence[:3])''',
      "4 · Conditions and loops":'''sequence = "ATGCGTAA"
for base in sequence:
    print(base)
gc_count = sequence.count("G") + sequence.count("C")
gc_percent = gc_count / len(sequence) * 100
if gc_percent >= 50:
    print("GC-rich example")
else:
    print("AT-rich example")
print("GC%:", round(gc_percent, 2))''',
      "5 · Functions":'''def gc_content(dna):
    dna = dna.upper()
    gc = dna.count("G") + dna.count("C")
    return gc / len(dna) * 100
sequence = "ATGCGTAA"
print("GC content:", round(gc_content(sequence), 2), "%")''',
      "6 · Biopython sequence objects":'''from Bio.Seq import Seq
dna = Seq("ATGCGTAA")
print("DNA:", dna)
print("Reverse complement:", dna.reverse_complement())
print("RNA:", dna.transcribe())
print("Protein:", dna.translate())
print("Length:", len(dna))''',
      "7 · Read a FASTA file with Biopython":'''from Bio import SeqIO
record = SeqIO.read("examples/beta_globin_practice_cds.fasta", "fasta")
print("ID:", record.id)
print("Description:", record.description)
print("Sequence length:", len(record.seq))
print("First 30 bases:", record.seq[:30])'''
    }
    topic=st.selectbox("Choose a Python learning module",list(py_topics),key="lab1_py_topic")
    pykey="lab1_py_editor"
    if pykey not in st.session_state or st.session_state.get("lab1_py_loaded_topic")!=topic:
        st.session_state[pykey]=py_topics[topic]
    st.session_state["lab1_py_loaded_topic"]=topic
    st.text_area("Your code (you can edit anything here)",key=pykey,height=300,help="Click inside the editor, change the code, and run it. If an error appears, read the message and check spelling, brackets and indentation.")
    st.caption("How to use: ① Select a lesson  ② Read the comments (#)  ③ Click Run  ④ Change one line  ⑤ Run again and compare.")
    if st.button("▶ Run my Python code",key="lab1_run_python"):
        try:
            st.success("Program executed.")
            st.code(run_student_code(st.session_state[pykey]),language="text")
        except Exception as e:st.error(f"{type(e).__name__}: {e}")
    st.markdown("**Core concepts**")
    st.markdown("- Variables store values; strings, integers, floats and Booleans represent common data types.")
    st.markdown("- Lists hold multiple items; indexing begins at zero.")
    st.markdown("- `if/else` selects a path; `for` repeats statements; functions package reusable operations.")
    st.markdown("- Biopython `Seq` objects support reverse complementation, transcription and translation.")


HISTORY = {
1:("1977–1982 · Public sequence databases","GenBank, EMBL and DDBJ emerged as major public nucleotide sequence repositories in the early 1980s. FASTA became a widely used plain-text exchange format; UniProt later consolidated protein sequence and annotation resources."),
2:("1970 · Needleman–Wunsch","Needleman and Wunsch published a dynamic-programming method for optimal global biological sequence alignment in 1970."),
3:("1981–1982 · Smith–Waterman and Gotoh","Smith and Waterman introduced local sequence alignment in 1981. Gotoh's 1982 formulation made affine-gap alignment practical in O(mn) time."),
4:("1978 and 1992 · PAM and BLOSUM","Dayhoff and colleagues developed PAM matrices from accepted point mutations. Henikoff and Henikoff introduced BLOSUM matrices in 1992 using conserved protein blocks."),
5:("1980s–1990s · Alignment statistics","As sequence databases expanded, statistical significance, coverage and evolutionary context became central to evaluating sequence matches beyond raw score or identity."),
6:("1990 · BLAST","Altschul and colleagues introduced BLAST in 1990 as a fast heuristic for finding local sequence similarities in large databases."),
7:("1997 onward · PSI-BLAST","PSI-BLAST extended BLAST by building a position-specific scoring matrix from significant hits and iterating searches to detect distant protein relatives."),
8:("1980s–2010s · Progressive MSA","Clustal methods evolved from early progressive alignment to ClustalW and Clustal Omega, improving alignment strategies and scalability."),
9:("2000s–2010s · MUSCLE and Jalview","MUSCLE introduced efficient progressive and iterative-refinement strategies. Jalview became a widely used environment for inspecting alignment conservation and annotations."),
10:("1990s–2000s · Profile HMMs and Pfam","Profile hidden Markov models enabled position-specific protein-family modelling. HMMER and Pfam made sensitive family and domain annotation practical at genome scale."),
11:("1980s–2000s · COI DNA barcoding","Mitochondrial cytochrome c oxidase subunit I became a widely used animal DNA barcode, supported by reference libraries and phylogenetic analyses."),
12:("1985 · Phylogenetic bootstrap","Felsenstein introduced bootstrap resampling for phylogenetic inference in 1985. Resampling alignment columns assesses how consistently clades are recovered."),
13:("2021 · AlphaFold2","AlphaFold2 substantially improved computational protein structure prediction. Confidence measures such as pLDDT and PAE help users interpret model reliability.")
}
JOKES=[
"Why did the DNA go to therapy? It had too many issues with its complementary partner.",
"Why was the bioinformatician calm? They had already aligned their expectations.",
"Why did the protein bring a map? It was trying to find its fold.",
"What did one nucleotide say to the other? Stop being so complementary!",
"Why did the algorithm break up with the sequence? Too many gaps in communication.",
"Why are phylogenetic trees bad at keeping secrets? Their branches always tell a story.",
"Why did the FASTA file feel confident? It had a strong header.",
"Why did the scientist love control groups? They kept the experiments grounded."
]
def explain_line(line):
    t=line.strip()
    if not t:return "Blank line separates logical blocks."
    if t.startswith("#"):return "Comment: explains the purpose of this step; Python does not execute it."
    if t.startswith(("import ","from ")):return "Imports a Python or bioinformatics library so its functions can be used."
    if t.startswith("def "):return "Defines a reusable function. Its indented statements run when the function is called."
    if t.startswith("for ") and t.endswith(":"):return "Starts a loop that repeats the indented statements for each item."
    if t.startswith("while ") and t.endswith(":"):return "Repeats the indented block while the condition remains true."
    if t.startswith("if ") and t.endswith(":"):return "Checks a condition and runs the indented block only when it is true."
    if "SeqIO.parse" in t or "SeqIO.read" in t:return "Reads sequence records from a file and makes their identifiers and sequences available."
    if "PairwiseAligner" in t:return "Creates a pairwise sequence aligner; its mode and scoring parameters define the alignment task."
    if "substitution_matrices.load" in t:return "Loads an amino-acid substitution matrix that scores residue pairs."
    if "translate(" in t:return "Translates nucleotide triplets (codons) into amino acids using the selected genetic code."
    if "reverse_complement" in t:return "Generates the reverse-complement sequence representing the opposite DNA strand."
    if "print(" in t:return "Displays a value so you can inspect the result."
    if "max(" in t:return "Selects the largest candidate score, commonly used in dynamic-programming alignment."
    if "return " in t:return "Sends a calculated value back to the code that called the function."
    if "=" in t and "==" not in t:return "Assigns a value to a variable. The variable stores data used later in the analysis."
    if t.endswith(":"):return "Begins an indented code block. Indentation determines which statements belong to it."
    return "Executes this statement as part of the analysis; interpret it together with the surrounding code."
def show_code_explanation(source):
    with st.expander("🧑‍🏫 Explain this program — beginner-friendly walkthrough"):
        st.caption("Read the explanation from top to bottom. Change one line, predict the effect, and then run the program.")
        rows=[{"Line":i,"Code":line[:110] or " ","Explanation":explain_line(line)} for i,line in enumerate(source.splitlines(),1) if line.strip()]
        st.dataframe(rows,use_container_width=True,hide_index=True)
def show_result_visuals(output):
    if not output:return
    st.markdown("#### Advanced result visualisations")
    if "DP matrix:" in output:
        rows=[]
        for line in output.split("DP matrix:",1)[1].splitlines():
            m=re.match(r"\s*(\[[\-\d,\s]+\])",line)
            if m:
                try:rows.append(ast.literal_eval(m.group(1)))
                except Exception:pass
        if rows and len({len(x) for x in rows})==1:
            st.markdown("**Dynamic-programming score matrix**")
            st.dataframe(rows,use_container_width=True)
            st.caption("Each cell stores the best score for a pair of sequence prefixes. The bottom-right cell contains the optimal global score.")
    scores=[]
    for line in output.splitlines():
        m=re.search(r"(BLOSUM\d+|PAM\d+).*?score\s*[:=]?\s*(-?\d+(?:\.\d+)?)",line,re.I)
        if m:scores.append({"Matrix":m.group(1).upper(),"Score":float(m.group(2))})
    if len(scores)>1:
        st.markdown("**Alignment score comparison**")
        st.bar_chart(scores,x="Matrix",y="Score",use_container_width=True)
        st.caption("Raw scores from different substitution matrices are not necessarily on a common scale.")
    lengths=[]
    for line in output.splitlines():
        m=re.search(r"([A-Za-z0-9_.-]+)\s+length\s+(\d+)",line)
        if m:lengths.append({"Sequence":m.group(1),"Length":int(m.group(2))})
    if len(lengths)>1:
        st.markdown("**Sequence-length comparison**")
        st.bar_chart(lengths,x="Sequence",y="Length",use_container_width=True)


# -----------------------------------------------------------------------------
# Interactive alignment comparison laboratory (Experiments 02–05)
# -----------------------------------------------------------------------------
def calculate_alignment_comparison(seq_a, seq_b, mode, match, mismatch, gap_open, gap_extend, matrix_name):
    """Calculate an alignment and interpretable metrics using Biopython."""
    from Bio import Align
    from Bio.Align import substitution_matrices
    a=(seq_a or "").replace(" ","").replace("\n","").upper()
    b=(seq_b or "").replace(" ","").replace("\n","").upper()
    if not a or not b:
        raise ValueError("Enter both sequences before running the comparison.")
    if len(a)>3000 or len(b)>3000:
        raise ValueError("For this interactive teaching comparison, each sequence is limited to 3,000 characters.")
    if any(ch not in "ACGTUN" for ch in a+b) and matrix_name=="DNA (match/mismatch)":
        raise ValueError("DNA sequences may contain A, C, G, T, U or N only.")
    aligner=Align.PairwiseAligner()
    aligner.mode=mode.lower()
    aligner.open_gap_score=float(gap_open)
    aligner.extend_gap_score=float(gap_extend)
    if matrix_name=="DNA (match/mismatch)":
        aligner.match_score=float(match)
        aligner.mismatch_score=float(mismatch)
    else:
        matrix=substitution_matrices.load(matrix_name)
        allowed=set(matrix.alphabet)
        bad=sorted(set(a+b)-allowed)
        if bad:
            raise ValueError(f"The selected {matrix_name} matrix does not support: {', '.join(bad)}. Use protein sequences and a compatible matrix.")
        aligner.substitution_matrix=matrix
    aln=aligner.align(a,b)[0]
    formatted=str(aln)
    aligned_a=[]; aligned_b=[]
    for line in formatted.splitlines():
        parts=line.split()
        if len(parts)>=3 and parts[0]=="target": aligned_a.append(parts[2])
        elif len(parts)>=3 and parts[0]=="query": aligned_b.append(parts[2])
    aa="".join(aligned_a); bb="".join(aligned_b)
    if not aa or not bb:
        # Fallback: coordinates still provide a reliable score, but report no fabricated alignment string.
        aa=a; bb=b
    paired=[(x,y) for x,y in zip(aa,bb) if x!="-" and y!="-"]
    identities=sum(x==y for x,y in paired)
    aligned_columns=max(len(aa),len(bb))
    gap_columns=sum(x=="-" or y=="-" for x,y in zip(aa,bb))
    identity=100*identities/max(1,len(paired))
    coverage_a=100*sum(x!="-" for x in aa)/len(a)
    coverage_b=100*sum(y!="-" for y in bb)/len(b)
    return {"score":float(aln.score),"aligned_a":aa,"aligned_b":bb,"identity":identity,
            "identities":identities,"paired":len(paired),"columns":aligned_columns,"gaps":gap_columns,
            "gap_percent":100*gap_columns/max(1,aligned_columns),"coverage_a":coverage_a,"coverage_b":coverage_b,
            "mode":mode,"matrix":matrix_name,"gap_open":float(gap_open),"gap_extend":float(gap_extend),
            "length_a":len(a),"length_b":len(b)}

def render_alignment_comparison(exp_number):
    st.markdown("### ⚖️ Interactive before-and-after alignment comparison")
    st.write("Use the baseline as your control. Change one or more settings in the modified analysis, run both, and compare the alignment and biological interpretation. For a fair experiment, change only one parameter at a time.")
    protein_exp=exp_number in (4,5)
    if protein_exp:
        default_a="MKWVTFISLLFLFSSAYS"
        default_b="MKWVTFISALFLFSSAYS"
        matrices=["BLOSUM62","BLOSUM45","BLOSUM80","PAM250","PAM30"]
        default_matrix="BLOSUM62"
        st.caption("Protein alignment mode: use amino-acid sequences. BLOSUM/PAM matrices score amino-acid substitutions.")
    else:
        default_a="GATTACAGATTACA"
        default_b="GATTTACAGTATCA"
        matrices=["DNA (match/mismatch)"]
        default_matrix=matrices[0]
        st.caption("Nucleotide alignment mode: use DNA sequences. Match and mismatch scores are used instead of protein substitution matrices.")
    with st.expander("🧬 Sequence inputs",expanded=True):
        ca,cb=st.columns(2)
        seq_a=ca.text_area("Sequence A / reference",value=default_a,key=f"compare_a_{exp_number}",height=100)
        seq_b=cb.text_area("Sequence B / query",value=default_b,key=f"compare_b_{exp_number}",height=100)
    st.markdown("#### Baseline parameters")
    b1,b2,b3,b4=st.columns(4)
    base_mode=b1.selectbox("Alignment mode",["Global","Local"],index=0,key=f"base_mode_{exp_number}")
    base_matrix=b2.selectbox("Scoring model",matrices,index=matrices.index(default_matrix),key=f"base_matrix_{exp_number}")
    base_open=b3.number_input("Gap-open score",value=-5.0,step=0.5,key=f"base_open_{exp_number}")
    base_extend=b4.number_input("Gap-extension score",value=-1.0,step=0.5,key=f"base_extend_{exp_number}")
    if not protein_exp:
        bm,bmm=st.columns(2)
        base_match=bm.number_input("Match score",value=2.0,step=0.5,key=f"base_match_{exp_number}")
        base_mismatch=bmm.number_input("Mismatch score",value=-1.0,step=0.5,key=f"base_mismatch_{exp_number}")
    else: base_match,base_mismatch=2.0,-1.0
    st.markdown("#### Modified parameters")
    m1,m2,m3,m4=st.columns(4)
    mod_mode=m1.selectbox("Alignment mode (modified)",["Global","Local"],index=["Global","Local"].index(base_mode),key=f"mod_mode_{exp_number}")
    mod_matrix=m2.selectbox("Scoring model (modified)",matrices,index=matrices.index(base_matrix),key=f"mod_matrix_{exp_number}")
    mod_open=m3.number_input("Gap-open score (modified)",value=-10.0,step=0.5,key=f"mod_open_{exp_number}")
    mod_extend=m4.number_input("Gap-extension score (modified)",value=-0.5,step=0.5,key=f"mod_extend_{exp_number}")
    if not protein_exp:
        mm,mmm=st.columns(2)
        mod_match=mm.number_input("Match score (modified)",value=base_match,step=0.5,key=f"mod_match_{exp_number}")
        mod_mismatch=mmm.number_input("Mismatch score (modified)",value=base_mismatch,step=0.5,key=f"mod_mismatch_{exp_number}")
    else: mod_match,mod_mismatch=base_match,base_mismatch
    if st.button("▶ Compare both alignments",key=f"run_compare_{exp_number}",type="primary"):
        try:
            before=calculate_alignment_comparison(seq_a,seq_b,base_mode,base_match,base_mismatch,base_open,base_extend,base_matrix)
            after=calculate_alignment_comparison(seq_a,seq_b,mod_mode,mod_match,mod_mismatch,mod_open,mod_extend,mod_matrix)
            st.session_state[f"alignment_compare_{exp_number}"]={"before":before,"after":after}
        except Exception as exc: st.error(f"Unable to calculate comparison: {exc}")
    result=st.session_state.get(f"alignment_compare_{exp_number}")
    if result:
        before,after=result["before"],result["after"]
        st.markdown("---\n### Comparison results")
        metric_rows=[("Alignment score","score"),("Identity (%)","identity"),("Gap columns","gaps"),("Gap columns (%)","gap_percent"),("Sequence A coverage (%)","coverage_a"),("Sequence B coverage (%)","coverage_b")]
        cols=st.columns(3)
        cols[0].markdown("**Metric**"); cols[1].markdown("**Baseline**"); cols[2].markdown("**Modified**")
        for label,key in metric_rows:
            cols=st.columns(3); cols[0].write(label); cols[1].write(f"{before[key]:.2f}" if isinstance(before[key],float) else before[key]); cols[2].write(f"{after[key]:.2f}" if isinstance(after[key],float) else after[key])
        left,right=st.columns(2)
        with left:
            st.markdown("**Baseline alignment**")
            st.code(f"A  {before['aligned_a']}\n   {''.join('|' if x==y and x!='-' else ' ' for x,y in zip(before['aligned_a'],before['aligned_b']))}\nB  {before['aligned_b']}",language="text")
            st.caption(f"{before['mode']} · {before['matrix']} · gap open {before['gap_open']:g}, extend {before['gap_extend']:g}")
        with right:
            st.markdown("**Modified alignment**")
            st.code(f"A  {after['aligned_a']}\n   {''.join('|' if x==y and x!='-' else ' ' for x,y in zip(after['aligned_a'],after['aligned_b']))}\nB  {after['aligned_b']}",language="text")
            st.caption(f"{after['mode']} · {after['matrix']} · gap open {after['gap_open']:g}, extend {after['gap_extend']:g}")
        st.markdown("#### What changed, and why?")
        score_delta=after['score']-before['score']; id_delta=after['identity']-before['identity']; gap_delta=after['gaps']-before['gaps']
        st.write(f"The alignment score changed by **{score_delta:+.2f}**, percentage identity by **{id_delta:+.2f} percentage points**, and the number of gap columns by **{gap_delta:+d}**.")
        explanations=[]
        if before['mode']!=after['mode']:
            explanations.append("The alignment objective changed from **"+before['mode'].lower()+"** to **"+after['mode'].lower()+"**. Global alignment optimises correspondence across the full sequences, whereas local alignment identifies the highest-scoring matching subsections. Scores from these two modes should not be treated as directly equivalent.")
        if before['matrix']!=after['matrix']:
            explanations.append("The substitution model changed. BLOSUM and PAM matrices encode different empirical substitution patterns and evolutionary distances; a different matrix can alter which conservative substitutions are favoured and where gaps are placed. Raw scores across different matrices are not directly comparable.")
        if before['gap_open']!=after['gap_open'] or before['gap_extend']!=after['gap_extend']:
            explanations.append("Gap penalties changed. A more negative gap-opening score discourages starting a new gap; a more negative extension score discourages lengthening an existing gap. This can shift the balance between mismatches and insertion/deletion representation.")
        if before['identity']!=after['identity']:
            explanations.append(f"Identity changed from {before['identity']:.2f}% to {after['identity']:.2f}%. This is a property of the selected alignment, not necessarily a change in the underlying evolutionary relationship. Check the aligned length and coverage before interpreting the difference.")
        if before['coverage_a']!=after['coverage_a'] or before['coverage_b']!=after['coverage_b']:
            explanations.append("Coverage changed. In particular, a local alignment may achieve a high identity over a shorter segment. High identity over a short region does not establish full-length similarity.")
        if before['gaps']!=after['gaps']:
            explanations.append("The number of gap columns changed, indicating that the algorithm selected a different representation of insertions/deletions under the new scoring scheme. Inspect gap positions and whether they interrupt known motifs or domains.")
        if not explanations: explanations.append("The reported summary metrics did not change. The tested parameter change may not affect the optimal alignment for these sequences; this is itself a useful observation. Try a more divergent pair or a different parameter range.")
        for item in explanations: st.markdown(f"- {item}")
        if after['identity']>before['identity'] and after['coverage_a']<before['coverage_a']:
            st.warning("The modified alignment has higher identity but lower coverage. Do not automatically call it biologically better: it may simply align a shorter, more conserved segment.")
        st.info("Scientific conclusion: alignment parameters influence the computational optimum and can change the reported similarity pattern. They do not change the biological sequences themselves. Select parameters appropriate to the expected evolutionary relationship and report the settings alongside the results.")
        st.download_button("⬇ Download comparison report",data=("VIRTUAL BIOINFORMATICS LAB — ALIGNMENT COMPARISON\n\n"+json.dumps(result,indent=2)),file_name=f"experiment_{exp_number:02d}_alignment_comparison.json",mime="application/json",key=f"download_compare_{exp_number}")


# -----------------------------------------------------------------------------
# Experiment-specific scientific results interpretation engine
# The engine only interprets values actually present in the student's output.
# It deliberately reports missing evidence instead of fabricating conclusions.
# -----------------------------------------------------------------------------
def _find_all(pattern, text, cast=str, flags=re.I):
    vals=[]
    for m in re.finditer(pattern,text,flags):
        try: vals.append(cast(m.group(1)))
        except (ValueError,TypeError): pass
    return vals

def _first(pattern,text,cast=str,default=None,flags=re.I):
    vals=_find_all(pattern,text,cast,flags)
    return vals[0] if vals else default

def _pct_identity(text):
    return _find_all(r"(?:identity|identities|%\s*identity)\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)\s*%?",text,float)

def _number_values(pattern,text):
    return _find_all(pattern,text,float)

def interpret_experiment_results(number, raw_text):
    """Return grounded, experiment-aware observations and interpretation."""
    text=(raw_text or "").strip()
    result={"title":"Scientific interpretation","observations":[],"meaning":[],"limitations":[],"next_steps":[],"status":"limited"}
    if not text:
        result["observations"].append("No program output or external-tool result was supplied.")
        result["meaning"].append("The engine needs the actual output to interpret this experiment. Run the code or paste the relevant results from the external tool.")
        result["limitations"].append("No biological conclusion can be drawn without observations, parameters and the sequence/database context.")
        return result

    # 01 — sequence records and database metadata
    if number==1:
        lengths=_find_all(r"\bLength\s*[:=]\s*(\d+)",text,int)
        mw=_find_all(r"\bMW\s*[:=]\s*([0-9.]+)",text,float)
        pi=_find_all(r"\bpI\s*[:=]\s*([0-9.]+)",text,float)
        accessions=re.findall(r"\b(?:[A-Z][0-9][A-Z0-9]{3,9}(?:\.\d+)?)\b",text)
        if accessions: result["observations"].append("Accession-like identifiers detected: "+", ".join(dict.fromkeys(accessions[:8]))+".")
        if lengths: result["observations"].append("Sequence length(s): "+", ".join(map(str,lengths))+" residues or nucleotides, according to the record type.")
        if mw: result["observations"].append("Calculated molecular mass value(s): "+", ".join(f"{x:.1f}" for x in mw)+" Da (as reported by the program).")
        if pi: result["observations"].append("Theoretical isoelectric point value(s): "+", ".join(f"{x:.2f}" for x in pi)+".")
        if lengths: result["meaning"].append("Sequence length describes the number of symbols in the retrieved record; for a protein this is the number of amino-acid residues, not the number of atoms or nucleotides.")
        if mw: result["meaning"].append("The molecular mass is a sequence-derived theoretical estimate. It does not account for post-translational modifications, bound ligands or experimental processing unless explicitly modelled.")
        if pi: result["meaning"].append("Theoretical pI estimates the pH at which the unmodified polypeptide has approximately zero net charge. It is not a measured pI.")
        if not (lengths or mw or pi or accessions): result["meaning"].append("The supplied output does not contain recognisable sequence metadata. Include the accession, organism, record length and any calculated protein properties.")
        result["limitations"] += ["An accession should be recorded with its version when available; a gene/protein name alone may be ambiguous.","A retrieved record's annotation and sequence depend on the database release and record version."]
        result["next_steps"].append("Compare the record description, accession, organism and sequence length with the source database entry.")

    # 02 — Needleman–Wunsch global alignment
    elif number==2:
        score=_first(r"(?:optimal\s+)?(?:alignment\s+)?score\s*[:=]\s*(-?\d+(?:\.\d+)?)",text,float)
        if score is not None: result["observations"].append(f"Reported global-alignment score: {score:g}.")
        aligned=re.findall(r"^\s*([A-Z\-]{3,})\s*$",text,re.M)
        if len(aligned)>=2:
            a,b=aligned[-2:]; cols=min(len(a),len(b)); ident=sum(x==y and x!='-' for x,y in zip(a[:cols],b[:cols])); gaps=sum(x=='-' or y=='-' for x,y in zip(a[:cols],b[:cols]))
            result["observations"].append(f"Two aligned strings were detected ({cols} columns); {ident} exact-match columns and {gaps} gap-containing columns.")
        if score is not None: result["meaning"].append("Needleman–Wunsch optimises an end-to-end alignment under the specified match, mismatch and gap scores. The score is conditional on those parameters; it is not a probability or a direct measure of evolutionary distance.")
        result["meaning"].append("A global alignment is most informative when the sequences are expected to be homologous across most or all of their lengths. Terminal gaps are part of the optimisation unless the implementation changes their treatment.")
        result["limitations"].append("Different scoring parameters can change both the optimal score and the placement of gaps. Multiple alignments may tie for the same optimum.")
        result["next_steps"].append("Change one scoring parameter at a time and compare the score, aligned strings, identity and gap placement.")

    # 03 — Smith–Waterman and affine gaps
    elif number==3:
        rows=re.findall(r"open\s*=\s*(-?\d+(?:\.\d+)?)\s*,\s*extend\s*=\s*(-?\d+(?:\.\d+)?)\s*,\s*score\s*=\s*(-?\d+(?:\.\d+)?)",text,re.I)
        if rows:
            for go,ge,sc in rows: result["observations"].append(f"Local alignment setting: gap-open {float(go):g}, gap-extension {float(ge):g}, reported score {float(sc):g}.")
            scores=[float(r[2]) for r in rows]
            result["meaning"].append("These scores describe the best local matching region for each gap-cost setting. A higher score within this controlled comparison indicates a more favourable local alignment under that particular scoring scheme.")
            if len(scores)>1: result["meaning"].append("Changes across settings show sensitivity to gap costs. The preferred setting should be judged using alignment length, biological plausibility and gap placement, not score alone.")
        else: result["observations"].append("No recognised gap-open / gap-extension / score triplets were detected.")
        result["limitations"].append("Affine gap cost is commonly calculated as gap-open + (k−1) × gap-extension for a gap of length k; confirm the convention used by the software.")
        result["limitations"].append("A local alignment identifies a high-scoring subsequence pair and does not imply that the full sequences are homologous over their entire lengths.")
        result["next_steps"].append("Record the aligned subsequences and their coordinates for each parameter set, then assess whether the same conserved region is retained.")

    # 04 — substitution matrix comparison
    elif number==4:
        blocks=re.findall(r"(BLOSUM\d+|PAM\d+)\s+score\s+(-?\d+(?:\.\d+)?)\s+identity\s+([0-9.]+)\s+gaps\s+(\d+)",text,re.I)
        for name,sc,ident,gaps in blocks: result["observations"].append(f"{name.upper()}: score {float(sc):g}; identity {float(ident):g}%; gap count {int(gaps)}.")
        if blocks: result["meaning"].append("The matrices encode different empirical/evolutionary substitution models. They can favour different residue matches and gap placements, so an alignment can change when the matrix changes.")
        else: result["observations"].append("No matrix/score/identity/gap summary in the expected format was detected. Paste the alignment summary if available.")
        result["limitations"].append("Raw scores from BLOSUM62 and PAM250 are not directly comparable as though they shared a common scale. Compare alignment coverage, identity, gap pattern and biological context alongside the score.")
        result["next_steps"].append("Check that both matrices were applied to the same sequences with identical gap penalties and alignment mode.")

    # 05 — parameter grid, close vs divergent pairs
    elif number==5:
        labels=re.findall(r"(?:pair|set|case)\s*[:=]?\s*(close|divergent)",text,re.I)
        matrices=re.findall(r"\b(BLOSUM\d+|PAM\d+)\b",text,re.I)
        scores=_find_all(r"\bscore\s*[:=]?\s*(-?\d+(?:\.\d+)?)",text,float)
        identities=_pct_identity(text)
        gaps=_find_all(r"\bgaps?\s*[:=]?\s*(\d+)",text,int)
        if labels: result["observations"].append("Pair categories represented: "+", ".join(labels)+".")
        if matrices: result["observations"].append("Matrices tested: "+", ".join(dict.fromkeys(x.upper() for x in matrices))+".")
        if scores: result["observations"].append(f"Detected {len(scores)} alignment score value(s); range {min(scores):g} to {max(scores):g}.")
        if identities: result["observations"].append(f"Detected identity values ranging from {min(identities):g}% to {max(identities):g}%.")
        if gaps: result["observations"].append(f"Detected gap counts ranging from {min(gaps)} to {max(gaps)}.")
        result["meaning"].append("This experiment evaluates parameter sensitivity. Closely related sequences generally retain more readily detectable residue similarity than more divergent pairs, but the observed pattern must be assessed from the actual alignments and coverage.")
        result["meaning"].append("A matrix designed for more divergent relationships may recover conservative substitutions differently from a matrix intended for close relationships. Gap penalties influence whether the alignment represents insertions/deletions or mismatched residues.")
        result["limitations"].append("Do not infer that the parameter combination with the numerically highest raw score is biologically best across different matrices or sequence pairs.")
        result["next_steps"].append("Summarise each pair separately and compare identity, aligned length, coverage and gaps within each fixed sequence-pair comparison.")

    # 06 — BLASTp external output
    elif number==6:
        evalues=_find_all(r"\bE\s*[- ]?value\s*[:=]?\s*([0-9.eE+-]+)",text,float)
        bits=_find_all(r"\bbit\s+score\s*[:=]?\s*([0-9.]+)",text,float)
        ids=_pct_identity(text); covers=_find_all(r"(?:query\s+)?coverage\s*[:=]?\s*([0-9.]+)\s*%?",text,float)
        if evalues: result["observations"].append("E-value(s): "+", ".join(f"{x:.3g}" for x in evalues[:10])+".")
        if bits: result["observations"].append("Bit score(s): "+", ".join(f"{x:g}" for x in bits[:10])+".")
        if ids: result["observations"].append("Percent identity value(s): "+", ".join(f"{x:g}%" for x in ids[:10])+".")
        if covers: result["observations"].append("Query coverage value(s): "+", ".join(f"{x:g}%" for x in covers[:10])+".")
        if evalues: result["meaning"].append("The E-value estimates the number of chance alignments with a score at least this good expected in a search of the specified size. Smaller values provide stronger evidence against a random match under the BLAST statistical model.")
        if ids: result["meaning"].append("Percent identity is the proportion of identical residues in the aligned region; it must be interpreted together with query coverage and alignment length.")
        if covers: result["meaning"].append("Query coverage indicates how much of the query participates in the alignment. High identity over a short region is not equivalent to high similarity across the complete query.")
        if not (evalues or bits or ids or covers): result["meaning"].append("The pasted text does not contain recognisable BLAST statistics. Include E-value, bit score, percent identity, query cover, accession and organism from the hit table.")
        result["limitations"].append("A significant BLAST match supports sequence similarity, but homology is an evolutionary relationship and is not expressed as a percentage.")
        result["limitations"].append("E-values depend on database size and search settings. Record the database, program, date and parameters.")
        result["next_steps"].append("Inspect the alignment, conserved motifs, query coverage and taxonomic context before assigning a functional annotation.")

    # 07 — BLAST variants and six-frame translation
    elif number==7:
        frames=re.findall(r"^\s*([+-][123])\s*:\s*([A-Z*]+)\s*$",text,re.M)
        if frames:
            for label,aa in frames: result["observations"].append(f"Reading frame {label}: {len(aa)} translated amino-acid symbols; {aa.count('*')} stop codon(s) represented.")
            result["meaning"].append("Six-frame translation examines three reading frames on each DNA strand. Candidate coding regions can be suggested by plausible open reading frames, but translation alone does not establish a gene or protein function.")
        programs=[p for p in ["blastn","blastp","blastx","tblastn","tblastx","PSI-BLAST"] if re.search(r"\b"+re.escape(p)+r"\b",text,re.I)]
        if programs: result["observations"].append("BLAST program names mentioned: "+", ".join(programs)+".")
        result["meaning"].append("Program selection depends on query and database type: nucleotide-to-nucleotide, protein-to-protein, or translated searches address different biological questions.")
        result["limitations"].append("The local translation exercise does not perform a database search. It cannot identify homologs or validate a coding region without external search and biological context.")
        result["next_steps"].append("For a candidate ORF, record strand, frame, start/stop positions and genetic code, then search the translated product against a suitable protein database.")

    # 08 — Clustal Omega MSA
    elif number==8:
        count=_first(r"Sequences\s*:\s*(\d+)",text,int); lengths=_find_all(r"length\s+(\d+)",text,int)
        if count is not None: result["observations"].append(f"Number of input sequences reported: {count}.")
        if lengths: result["observations"].append("Sequence lengths reported: "+", ".join(map(str,lengths))+" residues.")
        if count is not None and lengths: result["meaning"].append("Unequal sequence lengths are expected for homologous proteins with insertions, deletions or different terminal boundaries. Multiple sequence alignment introduces gaps to place homologous positions into corresponding columns.")
        result["meaning"].append("Conserved columns may indicate structural or functional constraints, whereas variable regions can reflect evolutionary divergence. Conservation alone does not prove a particular function.")
        result["limitations"].append("The supplied starter output reports input record counts and lengths, not an actual Clustal Omega alignment. No conservation or guide-tree conclusion is justified until the alignment output is supplied.")
        result["next_steps"].append("Paste the aligned FASTA or Clustal output and report the guide-tree/identity-matrix information to interpret conserved and variable regions.")

    # 09 — MUSCLE and conservation
    elif number==9:
        count=_first(r"Sequences\s*:\s*(\d+)",text,int); alen=_first(r"Alignment\s+length\s*:\s*(\d+)",text,int)
        conserved=re.findall(r"Fully\s+conserved\s+column\s*:\s*(\d+)\s+([A-Z])",text,re.I)
        if count is not None: result["observations"].append(f"Alignment contains {count} sequence(s).")
        if alen is not None: result["observations"].append(f"Alignment length: {alen} columns.")
        if conserved: result["observations"].append(f"{len(conserved)} fully conserved column(s) were listed; positions include: "+", ".join(x[0]+":"+x[1] for x in conserved[:12])+".")
        if conserved: result["meaning"].append("A fully conserved column contains the same residue in every sequence and no gap. Such positions may be subject to strong evolutionary constraint, although conservation does not independently establish biochemical function.")
        result["meaning"].append("Comparing MUSCLE and Clustal Omega is useful because differences in gap placement or residue correspondence can affect downstream conservation and residue mapping.")
        result["limitations"].append("The current starter script only reports fully conserved columns; it does not calculate a complete conservation score or compare two aligners unless both alignments are supplied.")
        result["next_steps"].append("Check conserved positions against known functional motifs and document whether numbering refers to alignment columns or ungapped mature-protein residues.")

    # 10 — HMMER / Pfam
    elif number==10:
        ev=_find_all(r"\bE[- ]?value\s*[:=]?\s*([0-9.eE+-]+)",text,float); scores=_find_all(r"\bscore\s*[:=]?\s*(-?[0-9.]+)",text,float)
        coords=re.findall(r"\b(?:from|start)\s*[:=]?\s*(\d+)\s*(?:to|[-–])\s*(\d+)",text,re.I)
        if ev: result["observations"].append("HMMER/Pfam E-value(s): "+", ".join(f"{x:.3g}" for x in ev[:10])+".")
        if scores: result["observations"].append("Score value(s): "+", ".join(f"{x:g}" for x in scores[:10])+".")
        if coords: result["observations"].append("Detected domain/sequence coordinate interval(s): "+", ".join(a+"–"+b for a,b in coords[:10])+".")
        result["meaning"].append("A profile HMM captures position-specific residue and gap patterns across a protein family. A statistically strong match can support family or domain membership, particularly when the aligned region and coverage are biologically plausible.")
        result["limitations"].append("A domain-level match may cover only part of a protein. Distinguish full-sequence E-values from conditional/domain E-values and inspect alignment coordinates and coverage.")
        result["next_steps"].append("Paste the HMMER --tblout/domtblout or Pfam/InterPro result, including model name, score, E-value, coordinates and database release.")

    # 11 — COI phylogeny
    elif number==11:
        taxa=_first(r"Taxa\s*:\s*(\d+)",text,int); lengths=_find_all(r"(\d+)\s*nt",text,int)
        if taxa is not None: result["observations"].append(f"Number of taxa/records reported: {taxa}.")
        if lengths: result["observations"].append("COI sequence lengths reported (nt): "+", ".join(map(str,lengths))+".")
        div=_find_all(r"length\s+divisible\s+by\s+3\s*:\s*(True|False)",text,str)
        if div: result["observations"].append("Reading-frame divisibility checks: "+", ".join(div)+".")
        result["meaning"].append("COI is a mitochondrial protein-coding marker widely used in animal identification. Sequence differences can provide phylogenetic signal, but the inferred relationships depend on taxon sampling, alignment, substitution model and tree-building method.")
        result["limitations"].append("The supplied starter script checks sequence counts and lengths only; it does not infer a phylogenetic tree or establish species relationships.")
        result["limitations"].append("Ensure sequences are genuine COI orthologues, use the appropriate mitochondrial genetic code and avoid mixing partial/non-overlapping regions without careful alignment.")
        result["next_steps"].append("Paste a Newick tree or MEGA output with method, model and branch lengths to interpret clades and evolutionary distances.")

    # 12 — bootstrap and tree visualization
    elif number==12:
        reps=_find_all(r"replicate\s+(\d+)",text,int)
        supports=_find_all(r"(?:bootstrap|support)\s*[:=]?\s*(\d+(?:\.\d+)?)\s*%?",text,float)
        if not supports:
            supports=_find_all(r"\)(\d{1,3}(?:\.\d+)?)\s*:",text,float)
        if reps: result["observations"].append(f"{len(reps)} bootstrap-style resampled alignment(s) were printed; replicate labels range from {min(reps)} to {max(reps)}.")
        if supports: result["observations"].append("Tree support value(s): "+", ".join(f"{x:g}%" for x in supports[:15])+".")
        result["meaning"].append("Bootstrap support measures how frequently a clade is recovered across resampled datasets under the specified pipeline. Higher values indicate greater resampling stability, not a direct probability that the clade is true.")
        result["limitations"].append("The included code demonstrates column resampling only; it does not infer trees for the replicates or calculate clade support. Five demonstration replicates are not adequate for a formal phylogenetic analysis.")
        result["next_steps"].append("Use a suitable number of bootstrap replicates in a phylogenetic program and interpret support together with branch lengths, model choice and taxon sampling.")

    # 13 — translation, AlphaFold confidence and structural comparison
    elif number==13:
        plen=_first(r"Length\s*[:=]\s*(\d+)",text,int); protein=re.search(r"Translated\s+protein\s*:\s*([A-Z*]+)",text,re.I)
        plddt=_find_all(r"pLDDT\s*[:=]?\s*([0-9.]+)",text,float); pae=_find_all(r"PAE\s*[:=]?\s*([0-9.]+)",text,float); rmsd=_find_all(r"RMSD\s*[:=]?\s*([0-9.]+)",text,float)
        if protein: result["observations"].append(f"Translated protein sequence detected ({len(protein.group(1))} amino-acid symbols): {protein.group(1)[:70]}"+("…" if len(protein.group(1))>70 else ""))
        if plen is not None: result["observations"].append(f"Reported translated protein length: {plen} residues.")
        if plddt: result["observations"].append("pLDDT value(s): "+", ".join(f"{x:g}" for x in plddt[:10])+".")
        if pae: result["observations"].append("PAE value(s): "+", ".join(f"{x:g}" for x in pae[:10])+".")
        if rmsd: result["observations"].append("RMSD value(s): "+", ".join(f"{x:g} Å" for x in rmsd[:10])+".")
        result["meaning"].append("Translation converts coding-strand codons into an amino-acid sequence under a selected genetic code. The result is a sequence prediction step, not a structure determination.")
        if plddt: result["meaning"].append("pLDDT is a local confidence estimate; higher values generally indicate greater confidence in local structure. It is not a direct measure of experimental accuracy.")
        if pae: result["meaning"].append("PAE describes uncertainty in the relative placement of residue pairs or structural regions; larger values indicate less certain relative positioning.")
        if rmsd: result["meaning"].append("RMSD quantifies coordinate differences after the stated structural superposition. It depends on atom selection, alignment method, structural coverage and flexibility.")
        result["limitations"].append("A short translated practice fragment is not necessarily a complete protein and cannot be treated as a full-length structure prediction input without validation.")
        result["limitations"].append("Predicted structures, confidence metrics and RMSD comparisons should be reported with model version, experimental reference, residue/atom selection and alignment coverage.")
        result["next_steps"].append("Paste AlphaFold confidence summaries and the PyMOL alignment/RMSD output, specifying the PDB reference and atom selection.")

    else:
        result["meaning"].append("No experiment-specific interpretation profile is configured for this session.")

    result["status"]="interpretable" if result["observations"] and not (len(result["observations"])==1 and "No program output" in result["observations"][0]) else "limited"
    return result

def render_scientific_interpretation(number, raw_text, key_suffix="main"):
    report=interpret_experiment_results(number,raw_text)
    st.markdown("### 🧬 Scientific interpretation of your results")
    if report["status"]=="interpretable":
        st.success("Results detected. The interpretation below is based on the values present in your submitted output.")
    else:
        st.info("A complete interpretation is not yet possible. See what information is missing below.")
    with st.container(border=True):
        st.markdown("#### 1 · What was observed")
        for item in report["observations"]: st.markdown(f"- {item}")
        st.markdown("#### 2 · Scientific meaning")
        for item in report["meaning"]: st.markdown(f"- {item}")
        st.markdown("#### 3 · Interpretation caveats")
        for item in report["limitations"]: st.markdown(f"- {item}")
        st.markdown("#### 4 · What to examine next")
        for item in report["next_steps"]: st.markdown(f"- {item}")
    st.caption("Teaching aid: interpretations are conditional on the supplied output and stated parameters. Verify database records, software settings and biological context before making a research conclusion.")
    return report

def make_report(exp, student, sid, date, answers):
    lines=[f"# 25BT2210 Virtual Lab Record — Experiment {exp['number']:02d}",f"**Title:** {exp['title']}",f"**Student:** {student or 'Not entered'}  ",f"**Student ID:** {sid or 'Not entered'}  ",f"**Date:** {date}", "", "## Aim",exp["aim"],"","## Procedure"]
    lines += [f"{i}. {v}" for i,v in enumerate(exp["procedure"],1)]
    for k,label in [("prelab","Pre-lab"),("analysis","Analysis and inference"),("conclusion","Conclusion"),("postlab","Post-lab")]:
        lines += ["",f"## {label}",answers.get(k,"")]
    lines += ["","## Code submitted","```python",answers.get("code",""),"```",""]
    return "\n".join(lines)


# ---------------- Bioinformatics Game Zone ----------------
def _award_game_points(game_key, points, badge=None):
    """Award a game once per completed challenge in the current browser session."""
    awards = st.session_state.setdefault("game_awards", {})
    if game_key not in awards:
        awards[game_key] = {"points": points, "badge": badge}
        st.session_state["game_xp"] = st.session_state.get("game_xp", 0) + points
        if badge:
            st.session_state.setdefault("game_badges", [])
            if badge not in st.session_state["game_badges"]:
                st.session_state["game_badges"].append(badge)
        return True
    return False


def render_game_zone():
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">PLAY · EXPLORE · DISCOVER · 25BT2210</div>
      <h1>🕹️ Bioinformatics Game Zone</h1>
      <p>Turn sequence analysis into a series of missions. Solve clues, decode DNA, hunt motifs and escape the virtual lab. Every challenge teaches a real bioinformatics concept.</p>
    </div>
    """, unsafe_allow_html=True)

    xp = st.session_state.get("game_xp", 0)
    badges = st.session_state.get("game_badges", [])
    c1, c2, c3 = st.columns(3)
    c1.metric("⭐ Experience points", xp)
    c2.metric("🏅 Badges earned", len(badges))
    c3.metric("🎯 Missions completed", len(st.session_state.get("game_awards", {})))
    st.progress(min(xp / 250, 1.0), text=f"Explorer progress · {xp}/250 XP")
    st.caption("Progress and rewards are stored in the current Streamlit session. They are not a permanent student account or institution-wide leaderboard.")

    st.markdown("""
    <div class="quiz-hero">
      <div class="quiz-mascot">
        <svg viewBox="0 0 180 130" role="img" aria-label="Friendly DNA game mascot">
          <path d="M42 12 C120 35 120 95 42 118 M42 12 C-2 40 -2 90 42 118" fill="none" stroke="#7c3aed" stroke-width="8" stroke-linecap="round"/>
          <path d="M22 25 L62 25 M10 48 L74 48 M10 78 L74 78 M22 105 L62 105" stroke="#06b6d4" stroke-width="6" stroke-linecap="round"/>
          <circle cx="112" cy="55" r="32" fill="#fde68a" stroke="#f59e0b" stroke-width="3"/>
          <circle cx="101" cy="50" r="3.5" fill="#1e293b"/><circle cx="123" cy="50" r="3.5" fill="#1e293b"/>
          <path d="M104 65 Q112 73 121 65" fill="none" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>
          <path d="M142 17 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5z" fill="#fbbf24"/>
        </svg>
      </div>
      <div><div class="eyebrow" style="color:#6d28d9">Your mission starts here</div>
      <h3>Welcome, Sequence Explorer! 🚀</h3>
      <p>Choose a mission below. Read the clue, make a prediction, test it and learn why the answer works. Hints are always available.</p></div>
    </div>
    """, unsafe_allow_html=True)

    games = st.tabs(["🗺️ Genome Treasure Hunt", "🧬 DNA Detective", "🔐 Codon Decoder", "🎯 Motif Hunter", "⚔️ Alignment Arena", "💻 Linux Escape Room"])

    # 1. Treasure hunt: staged, answer-checked progression.
    with games[0]:
        st.markdown("### 🗺️ The Missing Genome: a five-stage treasure hunt")
        st.write("A teaching dataset has gone missing from the virtual lab. Follow the clues to recover the sequence, inspect it and identify its biological message.")
        missions = [
            ("Stage 1 · Find the file", "The sequence is stored in a FASTA file. Which character normally begins a FASTA header?", [">", "#", "@", "&"], ">", "A FASTA header begins with the greater-than symbol (>)."),
            ("Stage 2 · Read the sequence", "A DNA sequence contains A, T, G and C. Which tool is commonly used to display a text file in a Linux terminal?", ["cat", "mkdir", "pwd", "touch"], "cat", "The cat command prints the contents of a text file."),
            ("Stage 3 · Find the start", "Which DNA triplet is the usual start codon in the standard genetic code?", ["ATG", "TAA", "TAG", "TGA"], "ATG", "ATG encodes methionine and commonly marks translation initiation."),
            ("Stage 4 · Decode the message", "The coding-strand DNA triplet is ATG. What mRNA codon corresponds to it?", ["AUG", "UAC", "ATG", "TAC"], "AUG", "The coding DNA strand has the same sequence as mRNA except T is replaced by U."),
            ("Stage 5 · Claim the treasure", "Which process uses an mRNA sequence to assemble an amino-acid chain?", ["Translation", "Replication", "Transcription", "Splicing"], "Translation", "Translation reads mRNA codons to synthesize a polypeptide.")
        ]
        stage = st.session_state.get("treasure_stage", 0)
        st.progress(stage / len(missions), text=f"Treasure route · {stage}/{len(missions)} stages cleared")
        if stage < len(missions):
            heading, question, options, answer, explanation = missions[stage]
            st.markdown(f'<div class="quiz-card"><div class="quiz-number">{heading.upper()}</div><b>{question}</b></div>', unsafe_allow_html=True)
            choice = st.radio("Choose your answer", options, key=f"treasure_choice_{stage}", index=None)
            with st.expander("💡 Need a clue?"):
                st.info(["Look at the first character of a FASTA record.", "Think of the simplest command that prints file contents.", "Think of the codon that commonly starts protein translation.", "Remember that RNA uses uracil (U), not thymine (T).", "This process happens at the ribosome."][stage])
            if st.button("Unlock next clue 🔓", key=f"treasure_submit_{stage}", type="primary"):
                if choice == answer:
                    st.success("Correct! " + explanation)
                    st.session_state["treasure_stage"] = stage + 1
                    if stage == len(missions) - 1:
                        _award_game_points("treasure_hunt", 50, "🗺️ Genome Treasure Hunter")
                        st.balloons()
                    st.rerun()
                else:
                    st.error("Not quite. Revisit the clue and try again — every good explorer checks the evidence.")
        else:
            st.success("🏆 Treasure recovered! You completed all five stages.")
            st.info("You followed a workflow from file format to sequence interpretation, linking Linux, DNA, RNA and protein synthesis.")
            st.button("Restart treasure hunt ↻", key="treasure_restart", on_click=lambda: st.session_state.update({"treasure_stage": 0}))
            st.caption("Reward: 50 XP · Badge: Genome Treasure Hunter")

    # 2. DNA Detective: sequence properties with transparent calculations.
    with games[1]:
        st.markdown("### 🧬 DNA Detective: crack the sequence")
        seq = "ATGCGTACGTTAGCGCATTA"
        st.markdown(f'<div class="terminal-hint">CASE FILE 07 · DNA sequence<br><span style="font-size:1.1rem;letter-spacing:.12em">{seq}</span></div>', unsafe_allow_html=True)
        st.write("A mystery DNA fragment has been recovered. Use the sequence evidence to answer the case questions.")
        detective_q = st.radio("Clue 1 · How many nucleotides are in this sequence?", ["18", "19", "20", "21"], key="detective_length", index=None)
        detective_gc = st.radio("Clue 2 · What is its GC content, rounded to the nearest whole percent?", ["40%", "45%", "50%", "55%"], key="detective_gc", index=None)
        detective_motif = st.radio("Clue 3 · Does the sequence contain the start-codon motif ATG?", ["Yes", "No"], key="detective_motif", index=None)
        if st.button("Submit detective report 🕵️", key="detective_submit", type="primary"):
            length_ok = detective_q == str(len(seq))
            gc = round(100 * (seq.count("G") + seq.count("C")) / len(seq))
            gc_ok = detective_gc == f"{gc}%"
            motif_ok = detective_motif == ("Yes" if "ATG" in seq else "No")
            score = sum([length_ok, gc_ok, motif_ok])
            st.session_state["detective_last_score"] = score
            st.markdown(f"**Case score: {score}/3**")
            st.write(f"Evidence: length = {len(seq)} nt; G+C = {seq.count('G') + seq.count('C')}; GC content = {gc}%; ATG present = {'yes' if 'ATG' in seq else 'no'}.")
            if score == 3:
                if _award_game_points("dna_detective", 30, "🕵️ DNA Detective"):
                    st.balloons()
                st.success("Case solved! +30 XP. Your observations match the sequence.")
            else:
                st.info("Use the evidence above to identify which clue needs another look. You can submit again.")
        st.caption("GC content = 100 × (number of G + number of C) / sequence length.")

    # 3. Codon decoder: biologically grounded, using standard genetic code.
    with games[2]:
        st.markdown("### 🔐 Codon Decoder: translate the secret message")
        st.write("A messenger RNA fragment has arrived. Decode each codon using the standard genetic code.")
        codon_options = {"AUG": "Methionine (Met)", "UUU": "Phenylalanine (Phe)", "GGC": "Glycine (Gly)", "UAA": "Stop"}
        codon = st.selectbox("Choose the codon to decode", list(codon_options), key="decoder_codon")
        guess = st.radio("Which result is correct?", ["Methionine (Met)", "Phenylalanine (Phe)", "Glycine (Gly)", "Stop"], key="decoder_guess", index=None)
        if st.button("Decode codon", key="decoder_submit", type="primary"):
            if guess == codon_options[codon]:
                if _award_game_points("codon_decoder_" + codon, 10, "🔐 Codon Cracker"):
                    st.success("Correct decoding! +10 XP.")
                else:
                    st.success("Correct! This codon challenge has already been credited.")
                st.info(f"{codon} → {codon_options[codon]}.")
            else:
                st.error(f"Not quite. {codon} corresponds to {codon_options[codon]} in the standard genetic code.")

    # 4. Motif hunter: find a short motif in a fixed sequence.
    with games[3]:
        st.markdown("### 🎯 Motif Hunter: find the pattern")
        motif_seq = "ATGACCGTATGAAATAGCCCATGTTT"
        st.markdown(f'<div class="terminal-hint">TARGET SEQUENCE<br><span style="letter-spacing:.1em">{motif_seq}</span></div>', unsafe_allow_html=True)
        motif = st.selectbox("Select the motif to search for", ["ATG", "TAA", "GGG", "CCCC"], key="motif_target")
        expected = [m.start() + 1 for m in re.finditer(f"(?={motif})", motif_seq)]
        st.write("Positions are reported using 1-based coordinates.")
        guess = st.text_input("Enter start positions separated by commas (example: 1, 8, 14)", key="motif_positions")
        with st.expander("💡 Hint"):
            st.write("Move along the sequence one nucleotide at a time. Overlapping motif matches should also be counted.")
        if st.button("Check motif locations", key="motif_submit", type="primary"):
            try:
                observed = [int(x.strip()) for x in guess.split(",") if x.strip()]
            except ValueError:
                observed = []
            if observed == expected:
                if _award_game_points("motif_hunter_" + motif, 15, "🎯 Motif Hunter"):
                    st.balloons()
                st.success(f"Perfect! {motif} occurs at positions {expected}. +15 XP.")
            else:
                st.error(f"Check again. The correct 1-based start positions are {expected or 'no matches'}.")
        st.caption("This is a simple exact-match scan. Real motif discovery may use position-specific scoring matrices and statistical backgrounds.")

    # 5. Alignment arena: transparent ungapped scoring exercise.
    with games[4]:
        st.markdown("### ⚔️ Alignment Arena: choose the better match")
        st.write("Compare two equal-length, pre-aligned DNA sequences. This mini-game uses a simple match/mismatch score and does not introduce gaps.")
        aseq, bseq = "ATGCCGTA", "ATGTCGTA"
        st.code(f"Sequence A  {aseq}\nSequence B  {bseq}", language="text")
        matches = sum(a == b for a, b in zip(aseq, bseq))
        mismatches = len(aseq) - matches
        score = st.radio("With +1 for a match and −1 for a mismatch, what is the alignment score?", ["4", "5", "6", "7"], key="arena_score", index=None)
        if st.button("Judge this alignment ⚖️", key="arena_submit", type="primary"):
            if score == str(matches - mismatches):
                if _award_game_points("alignment_arena", 20, "⚔️ Alignment Strategist"):
                    st.success("Correct score! +20 XP.")
                else:
                    st.success("Correct — this challenge is already credited.")
                st.write(f"{matches} matches − {mismatches} mismatches = {matches - mismatches}.")
            else:
                st.error(f"Not quite. Count the matching and mismatching columns: {matches} matches and {mismatches} mismatches.")
        st.caption("A full pairwise alignment algorithm also considers gap placement and penalties; this activity isolates the scoring concept.")

    # 6. Linux escape room: use the existing safe virtual shell.
    with games[5]:
        st.markdown("### 💻 Linux Escape Room: get the sequence out!")
        st.write("You are locked in the virtual data room. Use the classroom terminal commands to inspect the FASTA file and reveal the number of lines in it.")
        init_virtual_shell()
        st.markdown('<div class="terminal-hint">MISSION: determine the line count in HBB_HUMAN.fasta<br>Suggested command: wc -l HBB_HUMAN.fasta</div>', unsafe_allow_html=True)
        command = st.text_input("Enter a Linux command", key="escape_command", placeholder="e.g., wc -l HBB_HUMAN.fasta")
        if st.button("Run escape command ▶", key="escape_run", type="primary"):
            result = virtual_linux_command(command)
            st.session_state["escape_result"] = result
            st.session_state["escape_command_ok"] = command.strip() == "wc -l HBB_HUMAN.fasta" and result.strip() == "2"
        if "escape_result" in st.session_state:
            st.code(st.session_state["escape_result"], language="text")
            if st.session_state.get("escape_command_ok"):
                if _award_game_points("linux_escape", 25, "💻 Terminal Escape Artist"):
                    st.balloons()
                st.success("You escaped! +25 XP. You used a command to inspect a biological data file.")
            else:
                st.info("Try the suggested command. The expected result is the number of lines in the FASTA file.")
        with st.expander("🧰 Command cheat sheet"):
            st.markdown("- `pwd` — show the current directory\n- `ls` — list files\n- `cat filename` — display a file\n- `grep '>' filename` — find FASTA headers\n- `wc -l filename` — count lines")

    st.markdown("---")
    st.markdown("### 🏅 Your achievement shelf")
    earned = st.session_state.get("game_badges", [])
    if earned:
        st.write(" · ".join(earned))
    else:
        st.info("Your shelf is empty for now. Complete a mission to earn your first badge!")
    if st.button("Reset Game Zone progress", key="reset_game_progress"):
        for key in ["game_xp", "game_badges", "game_awards", "treasure_stage", "detective_last_score", "escape_result", "escape_command_ok"]:
            st.session_state.pop(key, None)
        st.rerun()



# ---------------- Creative Learning Studio ----------------
def _base_row(sequence):
    colors = {"A":"base-A", "T":"base-T", "G":"base-G", "C":"base-C", "U":"base-U"}
    return " ".join(f'<span class="base-chip {colors.get(b, "")}">{b}</span>' for b in sequence)


def render_learn_hub():
    st.markdown("""
    <div class="cartoon-banner">
      <div class="eyebrow" style="color:#6d28d9">WELCOME TO THE LEARN HUB · ZERO EXPERIENCE NEEDED</div>
      <h2>📚 Tiny lessons. Big discoveries. 🧠</h2>
      <p>Meet the molecules, understand the vocabulary, then try a mini activity. No scary jargon without an explanation!</p>
    </div>
    """, unsafe_allow_html=True)
    art = ROOT / "assets" / "bioinformatics_cartoon_dashboard.png"
    if art.exists():
        st.image(str(art), caption="Your learning universe — learn, create, experiment, play and discover!", use_container_width=True)
    lessons = st.tabs(["🧬 DNA basics", "🧾 DNA → RNA → Protein", "🧩 Sequence analysis", "🧪 What is bioinformatics?"])
    with lessons[0]:
        st.markdown("### DNA is a four-letter instruction book 📖")
        st.write("DNA is a molecule that stores biological information. Its sequence is written using four bases: adenine (A), thymine (T), guanine (G) and cytosine (C).")
        st.markdown(_base_row("ATGCATGC"), unsafe_allow_html=True)
        st.markdown('<div class="speech-bubble">DNA buddy says: “A pairs with T, and G pairs with C. We stick together!” 🤝</div>', unsafe_allow_html=True)
        st.markdown("**Remember:** A–T and G–C are complementary base pairs in ordinary double-stranded DNA.")
    with lessons[1]:
        st.markdown("### The central dogma: information has a journey 🚦")
        a,b,c = st.columns(3)
        a.markdown('<div class="learning-card"><div class="learning-emoji">🧬</div><h3>DNA</h3><p>Stores genetic information.</p></div>', unsafe_allow_html=True)
        b.markdown('<div class="learning-card"><div class="learning-emoji">📝</div><h3>RNA</h3><p>RNA is produced by transcription.</p></div>', unsafe_allow_html=True)
        c.markdown('<div class="learning-card"><div class="learning-emoji">🧱</div><h3>Protein</h3><p>Ribosomes translate mRNA codons.</p></div>', unsafe_allow_html=True)
        st.info("DNA → transcription → RNA → translation → protein. This is a simplified introduction; biological information flow has additional layers and exceptions.")
    with lessons[2]:
        st.markdown("### What does a sequence analyst do? 🔎")
        st.write("A sequence analyst compares DNA, RNA or protein sequences to identify similarities, motifs, coding regions and possible biological relationships.")
        st.markdown("- **FASTA:** a common text format for biological sequences.\n- **Alignment:** arranging sequences to compare corresponding positions.\n- **Motif:** a recurring sequence pattern of potential biological importance.\n- **GC content:** the percentage of bases that are G or C in a DNA sequence.")
    with lessons[3]:
        st.markdown("### Bioinformatics = biology + data + computing 💻")
        st.write("Bioinformatics develops and applies computational methods to store, retrieve, analyse and interpret biological data.")
        st.markdown('<div class="fun-callout">😎 Think of it this way: biology gives us the questions, data gives us evidence, and computing helps us investigate patterns.</div>', unsafe_allow_html=True)


def render_creative_studio():
    st.markdown("""
    <div class="cartoon-banner">
      <div class="eyebrow" style="color:#6d28d9">CREATIVE STUDIO · BUILD IT · CHANGE IT · SEE WHAT HAPPENS</div>
      <h2>🎨 Welcome to the molecular playground!</h2>
      <p>Drag your curiosity in. Build molecules, play with mutations and create your own mini bioinformatics investigation. Lab coats optional; curiosity compulsory! 😄</p>
    </div>
    """, unsafe_allow_html=True)
    art = ROOT / "assets" / "bioinformatics_cartoon_dashboard.png"
    if art.exists():
        st.image(str(art), use_container_width=True)
    st.markdown('<div class="speech-bubble">🧑‍🔬 Professor Noodle says: “Make a prediction first. Then let the data surprise you!”</div>', unsafe_allow_html=True)
    studio = st.tabs(["🧬 Build-a-DNA", "🔄 Central Dogma", "⚡ Mutation Lab", "🧩 Sequence Puzzle", "🧪 Design-a-Gene", "📊 Mini Investigation"])

    with studio[0]:
        st.markdown("### Build-a-DNA Studio")
        st.write("Choose a sequence and inspect its complementary strand. Watch how each base pairs with its partner.")
        dna = st.text_input("Enter a short DNA sequence (A, T, G, C only)", value="ATGCCGTA", key="studio_dna").upper().replace(" ", "")
        if dna and re.fullmatch(r"[ATGC]+", dna):
            comp = dna.translate(str.maketrans("ATGC", "TACG"))
            st.markdown("**Your DNA strand**", unsafe_allow_html=True)
            st.markdown(_base_row(dna), unsafe_allow_html=True)
            st.markdown("**Complementary strand**", unsafe_allow_html=True)
            st.markdown(_base_row(comp), unsafe_allow_html=True)
            st.markdown('<div class="fun-callout">🧲 Base-pair rule: A ↔ T and G ↔ C. The two strands are complementary and run antiparallel in a DNA duplex.</div>', unsafe_allow_html=True)
            x,y,z = st.columns(3)
            x.metric("Length", f"{len(dna)} nt")
            y.metric("GC content", f"{100*(dna.count('G')+dna.count('C'))/len(dna):.1f}%")
            z.metric("A–T pairs", dna.count("A")+dna.count("T"))
            st.caption("This is a sequence-level base-pairing model, not an atomistic 3D molecular simulation.")
        elif dna:
            st.error("DNA sequence contains an invalid character. Please use A, T, G and C only.")

    with studio[1]:
        st.markdown("### Central Dogma Simulator")
        st.write("Enter a coding-strand DNA sequence. The simulator converts T to U and translates complete codons in the selected reading frame.")
        dna_input = st.text_input("Coding-strand DNA", value="ATGGCTTTTGAATAG", key="central_dna").upper().replace(" ", "")
        frame = st.selectbox("Reading frame", [0,1,2], format_func=lambda x: f"Frame {x+1}", key="central_frame")
        codon_table = {
            "TTT":"F","TTC":"F","TTA":"L","TTG":"L","TCT":"S","TCC":"S","TCA":"S","TCG":"S","TAT":"Y","TAC":"Y","TAA":"*","TAG":"*","TGT":"C","TGC":"C","TGA":"*","TGG":"W",
            "CTT":"L","CTC":"L","CTA":"L","CTG":"L","CCT":"P","CCC":"P","CCA":"P","CCG":"P","CAT":"H","CAC":"H","CAA":"Q","CAG":"Q","CGT":"R","CGC":"R","CGA":"R","CGG":"R",
            "ATT":"I","ATC":"I","ATA":"I","ATG":"M","ACT":"T","ACC":"T","ACA":"T","ACG":"T","AAT":"N","AAC":"N","AAA":"K","AAG":"K","AGT":"S","AGC":"S","AGA":"R","AGG":"R",
            "GTT":"V","GTC":"V","GTA":"V","GTG":"V","GCT":"A","GCC":"A","GCA":"A","GCG":"A","GAT":"D","GAC":"D","GAA":"E","GAG":"E","GGT":"G","GGC":"G","GGA":"G","GGG":"G"}
        if dna_input and re.fullmatch(r"[ATGC]+", dna_input):
            coding = dna_input[frame:]
            codons = [coding[i:i+3] for i in range(0, len(coding)-2, 3)]
            mrna = coding.replace("T","U")
            protein = "".join(codon_table.get(c, "?") for c in codons)
            st.markdown("**mRNA**")
            st.code(" ".join(mrna[i:i+3] for i in range(0,len(mrna)-2,3)), language="text")
            st.markdown("**Translated amino-acid sequence (one-letter code)**")
            st.markdown(f'<div class="speech-bubble" style="font-size:1.15rem;letter-spacing:.12em">{protein or "No complete codon"}</div>', unsafe_allow_html=True)
            st.caption("M = methionine; * = stop codon. Translation here is a simple standard-code exercise; it does not predict biological expression.")
            with st.expander("Show codon-by-codon decoding"):
                for c in codons:
                    st.write(f"{c} → {codon_table.get(c, '?')}")
        elif dna_input:
            st.error("Please enter a DNA sequence using A, T, G and C only.")

    with studio[2]:
        st.markdown("### Mutation Lab ⚡")
        st.write("Change one nucleotide and compare the original and mutated sequence. What type of mutation did you create?")
        original = st.text_input("Original DNA", value="ATGGCTTAA", key="mutation_original").upper().replace(" ","")
        if original and re.fullmatch(r"[ATGC]+", original):
            pos = st.number_input("Position to edit (1-based)", min_value=1, max_value=len(original), value=min(4,len(original)), step=1, key="mutation_pos")
            replacement = st.selectbox("New base", ["A","T","G","C"], key="mutation_newbase")
            changed = original[:pos-1] + replacement + original[pos:]
            st.markdown("**Original**", unsafe_allow_html=True); st.markdown(_base_row(original), unsafe_allow_html=True)
            st.markdown("**After your edit**", unsafe_allow_html=True); st.markdown(_base_row(changed), unsafe_allow_html=True)
            if changed == original:
                st.info("No change yet — choose a different base to create a substitution.")
            else:
                st.success(f"Substitution at position {pos}: {original[pos-1]} → {replacement}.")
                st.write("This is a single-nucleotide substitution. Its effect on a protein depends on the reading frame and codon context.")
        elif original:
            st.error("Use A, T, G and C only.")

    with studio[3]:
        st.markdown("### Sequence Puzzle Builder 🧩")
        target = "ATGCCGTAA"
        st.write("Reconstruct the target sequence by selecting the correct fragments in order.")
        fragments = ["TAA", "ATG", "CCG"]
        order = st.multiselect("Arrange the fragments in sequence order", fragments, default=[], key="puzzle_fragments")
        if st.button("Check my sequence", key="puzzle_check", type="primary"):
            built = "".join(order)
            if built == target:
                st.balloons()
                st.success("Puzzle solved! ATGCCGTAA — sequence detective level unlocked! 🏆")
            else:
                st.error("Not there yet. Think about the start codon and the order of the remaining fragments.")
        st.caption("This puzzle uses three non-overlapping fragments; it is a learning activity, not a sequence assembly algorithm.")

    with studio[4]:
        st.markdown("### Design-a-Gene Challenge 🧬")
        st.write("Create a short hypothetical coding sequence that starts with ATG and ends with a stop codon. This exercise checks sequence format and simple design constraints; it does not guarantee expression.")
        gene = st.text_input("Your designed coding sequence", value="ATGGCTGCTTAA", key="design_gene").upper().replace(" ","")
        if gene and re.fullmatch(r"[ATGC]+", gene):
            checks = [
                ("Starts with ATG", gene.startswith("ATG")),
                ("Length is divisible by 3", len(gene)%3 == 0),
                ("Ends with a stop codon", len(gene)>=3 and gene[-3:] in {"TAA","TAG","TGA"}),
                ("Contains no internal in-frame stop codon", all(gene[i:i+3] not in {"TAA","TAG","TGA"} for i in range(3,max(3,len(gene)-3),3)))
            ]
            for label, ok in checks:
                st.write(("✅" if ok else "🔎") + " " + label)
            st.progress(sum(ok for _,ok in checks)/len(checks))
            if all(ok for _,ok in checks):
                st.success("All four design checks passed! Your hypothetical ORF meets these simple constraints. 🎉")
            else:
                st.info("Adjust the sequence and check again. A valid open reading frame is only one part of gene design.")
        elif gene:
            st.error("Only A, T, G and C are allowed.")

    with studio[5]:
        st.markdown("### Mini Investigation: does GC content change? 📊")
        st.write("Compare two DNA sequences and make an observation. The goal is to describe the data, not guess a biological cause.")
        s1 = st.text_input("Sequence A", "ATATGCGC", key="invest_s1").upper().replace(" ","")
        s2 = st.text_input("Sequence B", "GGGCCCAA", key="invest_s2").upper().replace(" ","")
        if s1 and s2 and re.fullmatch(r"[ATGC]+",s1) and re.fullmatch(r"[ATGC]+",s2):
            gc1=100*(s1.count("G")+s1.count("C"))/len(s1)
            gc2=100*(s2.count("G")+s2.count("C"))/len(s2)
            d1,d2=st.columns(2)
            d1.metric("Sequence A · GC%",f"{gc1:.1f}%")
            d2.metric("Sequence B · GC%",f"{gc2:.1f}%")
            st.bar_chart({"GC content (%)":[gc1,gc2]}, use_container_width=True)
            st.text_area("Write one observation and one cautious interpretation", key="invest_observation", placeholder="Observation: ...\nInterpretation: ...")
        else:
            st.warning("Enter valid DNA sequences using A, T, G and C.")


with st.sidebar:
    st.markdown("## 🧬 Virtual Bioinformatics Lab")
    st.caption("25BT2210 · 2026–27 · KLEF")
    page = st.radio("LAB NAVIGATION",["🏠 Lab Home","📚 Learn Hub","🎨 Creative Studio","🕹️ Game Zone"]+[f"🧪 {e['number']:02d} · {e['title']}" for e in EXPERIMENTS]+["📘 Workbook & Help"],label_visibility="collapsed",key="nav_page")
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
    st.markdown("### Your learning playground")
    home_cols = st.columns(3)
    home_cols[0].markdown('<div class="learning-card"><div class="learning-emoji">📚</div><h3>Learn Hub</h3><p>Short concept lessons and friendly explanations.</p></div>', unsafe_allow_html=True)
    home_cols[1].markdown('<div class="learning-card"><div class="learning-emoji">🎨</div><h3>Creative Studio</h3><p>Build DNA, simulate mutations and create sequences.</p></div>', unsafe_allow_html=True)
    home_cols[2].markdown('<div class="learning-card"><div class="learning-emoji">🕹️</div><h3>Game Zone</h3><p>Play missions, solve puzzles and earn rewards.</p></div>', unsafe_allow_html=True)
    st.markdown("### Choose your experiment")
    st.write("Every session follows the laboratory workbook structure: aim, learning outcomes, theory, procedure, coding/practical activity, results, analysis, conclusion and viva preparation.")
    cols=st.columns(3)
    for i,e in enumerate(EXPERIMENTS):
        with cols[i%3]:
            st.markdown(f"""<div class="panel"><div class="tag">SESSION {e['number']:02d}</div><h4>{e['title']}</h4><p class="smallmuted">{e['aim']}</p></div>""",unsafe_allow_html=True)
    st.markdown("### How to use the virtual lab")
    st.markdown("""<div class="panel"><b>1 · Prepare</b> Read the aim, outcomes, theory and pre-lab prompts.<br><br><b>2 · Perform</b> Follow the numbered procedure and use the supplied data or your own sequences.<br><br><b>3 · Code</b> Edit the starter program, run it and inspect the output. Try parameter changes and document what changes.<br><br><b>4 · Interpret</b> Complete the analysis, inference and conclusion sections. Use the viva questions to check understanding.<br><br><b>5 · Submit</b> Download a Markdown lab record containing your entries and code.</div>""",unsafe_allow_html=True)
    st.info("The workbook PDF is included in the repository under assets/ and is available from the Workbook & Help page.")
elif page == "📚 Learn Hub":
    render_learn_hub()
elif page == "🎨 Creative Studio":
    render_creative_studio()
elif page == "🕹️ Game Zone":
    render_game_zone()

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
    tabs=st.tabs(["📖 Concept & Aim","🧭 Procedure","💻 Code Lab","🧪 Results & Notebook","⚖️ Compare Alignments","🎓 Viva & Review"])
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
        htitle,hbody=HISTORY[n]
        with st.popover("🕰️ Historical milestone"):
            st.markdown(f"**{htitle}**")
            st.write(hbody)
        with st.popover("😄 Random science joke"):
            st.markdown(f'<div class="joke-card">{random.choice(JOKES)}</div>',unsafe_allow_html=True)
            if st.button("Tell me another one",key=f"joke_again_{n}"):
                st.rerun()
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
        if n==1:
            render_experiment1_foundations()
    with tabs[2]:
        st.markdown("### Editable programming workspace")
        st.caption("Start with the workbook-aligned example, then modify the sequence, scoring parameters, data or analysis as instructed.")
        code_key=f"code_{n}"
        if code_key not in st.session_state: st.session_state[code_key]=STARTERS[str(n)]
        left,right=st.columns([1.4,1])
        with left:
            st.text_area("Python editor — edit this code",key=code_key,height=420)
            show_code_explanation(st.session_state[code_key])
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
            show_result_visuals(st.session_state[f"output_{n}"])
            st.session_state[f"interpretation_report_{n}"]=render_scientific_interpretation(n,st.session_state[f"output_{n}"],"code")
    with tabs[3]:
        st.markdown("### Digital laboratory record")
        st.markdown("### 🔬 Interpret your actual experimental output")
        st.write("For Python exercises, the latest run output is loaded automatically. For BLAST, Clustal Omega, HMMER, MEGA, AlphaFold or PyMOL activities, paste the relevant external-tool output below.")
        default_result=st.session_state.get(f"output_{n}","")
        pasted=st.text_area("Program output / external-tool results",value=default_result,key=f"interpret_input_{n}",height=180,placeholder="Paste actual scores, alignments, E-values, sequence statistics, tree output or structural metrics...")
        if st.button("🧬 Interpret these results",key=f"interpret_button_{n}",type="primary"):
            st.session_state[f"interpreted_text_{n}"]=pasted
        if f"interpreted_text_{n}" in st.session_state:
            st.session_state[f"interpretation_report_{n}"]=render_scientific_interpretation(n,st.session_state[f"interpreted_text_{n}"],"record")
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
            if st.session_state.get(f"interpreted_text_{n}"):
                report += "\n\n## Program / external-tool output interpreted\n```text\n"+st.session_state[f"interpreted_text_{n}"]+"\n```\n"
            interp=st.session_state.get(f"interpretation_report_{n}")
            if interp:
                report += "\n## Scientific interpretation\n"
                for section,key in [("Observed results","observations"),("Scientific meaning","meaning"),("Limitations","limitations"),("Recommended next steps","next_steps")]:
                    report += "\n### "+section+"\n"+"\n".join("- "+x for x in interp.get(key,[]))+"\n"
            st.download_button("⬇ Download experiment record (.md)",report,file_name=f"25BT2210_Exp{n:02d}_LabRecord.md",mime="text/markdown")
            st.markdown("#### Saved record preview")
            st.markdown(report[:5000])
        else:
            st.info("Complete the record and click Save. Session data is not a permanent student account or cloud database.")
    with tabs[4]:
        if n in (2,3,4,5):
            render_alignment_comparison(n)
        else:
            st.info("The interactive parameter-comparison workspace is designed for Experiments 02–05, which focus on pairwise alignment algorithms, substitution matrices and gap penalties.")
            st.markdown("For this experiment, use the Results & Notebook tab to compare actual outputs and document the biological interpretation.")
    with tabs[5]:
        st.markdown("### 🎯 Viva arena · 10 quick-fire questions")
        st.markdown("""
        <div class="quiz-hero">
          <div class="quiz-mascot">
            <svg viewBox="0 0 180 130" role="img" aria-label="Cute cartoon DNA mascot">
              <path d="M42 12 C120 35 120 95 42 118 M42 12 C-2 40 -2 90 42 118" fill="none" stroke="#7c3aed" stroke-width="8" stroke-linecap="round"/>
              <path d="M22 25 L62 25 M10 48 L74 48 M10 78 L74 78 M22 105 L62 105" stroke="#06b6d4" stroke-width="6" stroke-linecap="round"/>
              <circle cx="112" cy="55" r="32" fill="#fde68a" stroke="#f59e0b" stroke-width="3"/>
              <circle cx="101" cy="50" r="3.5" fill="#1e293b"/><circle cx="123" cy="50" r="3.5" fill="#1e293b"/>
              <path d="M104 65 Q112 73 121 65" fill="none" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>
              <path d="M88 89 Q112 105 136 89" fill="none" stroke="#fb7185" stroke-width="7" stroke-linecap="round"/>
              <path d="M142 17 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5z" fill="#fbbf24"/>
            </svg>
          </div>
          <div>
            <div class="eyebrow" style="color:#6d28d9">No pressure · Just practice</div>
            <h3>Pick your answer. Own your learning. 🚀</h3>
            <p>10 questions · 4 options each · 1 mark per question. Submit when you are ready. Wrong answers are just plot twists in your learning story!</p>
          </div>
        </div>
        """,unsafe_allow_html=True)
        from lab_content import MCQ_ANSWERS
        questions=exp["viva"]+exp["prelab"]
        correct_answers=MCQ_ANSWERS[n]
        result_key=f"quiz_result_{n}"
        option_map={}
        for qi,question in enumerate(questions):
            correct=correct_answers[qi]
            distractors=[v for j,v in enumerate(correct_answers) if j!=qi]
            rng=random.Random(2500+n*100+qi)
            rng.shuffle(distractors)
            opts=[correct]+distractors[:3]
            rng.shuffle(opts)
            option_map[qi]=(opts,correct)
            st.markdown(f'<div class="quiz-card"><div class="quiz-number">QUESTION {qi+1:02d} / 10 <span>🧠</span></div><b>{question}</b></div>',unsafe_allow_html=True)
            st.radio("Choose one answer",opts,key=f"mcq_{n}_{qi}",index=None,label_visibility="collapsed")
        c1,c2=st.columns(2)
        submit=c1.button("✨ Submit my answers",key=f"submit_mcq_{n}",type="primary",use_container_width=True)
        retry=c2.button("🔁 Try again",key=f"retry_mcq_{n}",use_container_width=True)
        if retry:
            for qi in range(10):st.session_state.pop(f"mcq_{n}_{qi}",None)
            st.session_state.pop(result_key,None)
            st.rerun()
        if submit:
            missing=[i+1 for i in range(10) if st.session_state.get(f"mcq_{n}_{i}") is None]
            if missing:
                st.warning("Almost there! Answer these before submitting: "+", ".join(map(str,missing)))
            else:
                st.session_state[result_key]=sum(st.session_state[f"mcq_{n}_{i}"]==option_map[i][1] for i in range(10))
        if result_key in st.session_state:
            score=st.session_state[result_key]
            a,b,c=st.columns(3)
            a.metric("Your score",f"{score}/10")
            b.metric("Percentage",f"{score*10}%")
            c.metric("Correct answers",score)
            st.progress(score/10)
            if score==10:
                st.balloons()
                st.success("LEGENDARY! 🏆 Your brain just did a double-helix victory dance. Even DNA polymerase needs a moment to catch up!")
            elif score>=8:
                st.success("Main-character energy! 🌟 Your concepts are looking strong. Keep that scientific curiosity switched on.")
            elif score>=5:
                st.info("Nice progress! 💪 You are building the right connections. Review the answer notes and give it another shot.")
            else:
                st.warning("Plot twist, not a disaster! 😄 Every scientist starts by asking questions. Review the concepts, then try again.")
            st.markdown("### 🔍 Answer reveal · Learn from every question")
            for qi,q in enumerate(questions):
                chosen=st.session_state.get(f"mcq_{n}_{qi}")
                correct=option_map[qi][1]
                with st.expander(f"{'✅' if chosen==correct else '🧩'} Question {qi+1}: {'Correct · +1 mark' if chosen==correct else 'Not quite · 0 marks'}"):
                    st.write(q)
                    if chosen==correct:
                        st.success("You got it! " + correct)
                    else:
                        st.info("Correct answer: " + correct)
                        st.caption("Your answer: " + str(chosen))
                    st.caption("Why this matters: " + correct + " This is the key idea to remember when you perform or interpret this experiment.")
        joke_col, joke_btn_col=st.columns([4,1])
        with joke_col:
            st.markdown(f'<div class="joke-card">😄 <b>Science break:</b> {random.choice(JOKES)}</div>',unsafe_allow_html=True)
        with joke_btn_col:
            if st.button("Another joke 🎲",key=f"quiz_joke_{n}",use_container_width=True):
                st.rerun()
        st.markdown("### Post-lab / extension questions")
        for i,q in enumerate(exp["postlab"],1):st.markdown(f"**{i}.** {q}")
        st.markdown("### Self-review checklist")
        self_review_items = [
            "I can explain the objective and underlying principle.",
            "I completed the practical procedure and recorded parameters.",
            "I modified and ran the code or completed the external tool activity.",
            "I interpreted the results without overstating the evidence.",
            "I can explain why each MCQ answer is correct.",
        ]
        # Use the experiment number and checklist position for a guaranteed-unique,
        # stable key. Text prefixes are not unique (several items begin with "I can").
        for check_idx, item in enumerate(self_review_items):
            st.checkbox(item, key=f"self_review_{n}_{check_idx}")
        st.caption("This is formative self-assessment. Use the workbook's evaluator section and viva-voce process for formal assessment.")
