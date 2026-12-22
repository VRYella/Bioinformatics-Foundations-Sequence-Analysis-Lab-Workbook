EXPERIMENTS = [{'number': 1,
  'title': 'Getting Started: Bioinformatics, Linux, Python and Biological Databases',
  'aim': 'Learn what bioinformatics is, practise a few computer commands, write simple Python programs and find DNA or protein information in online databases. No previous programming or molecular biology experience is required. '
         'sequence records from NCBI and UniProt.',
  'outcomes': ['Navigate the Linux file system and manage analysis files.',
               'Run Python scripts and use Biopython sequence objects.',
               'Retrieve and document records from NCBI and UniProt.'],
  'theory': 'Sequence analysis begins with obtaining the correct record in a usable format. NCBI hosts '
            'GenBank, RefSeq and linked databases; UniProt provides protein sequences and functional '
            'annotation. Swiss-Prot is manually curated, whereas TrEMBL is automatically annotated. FASTA '
            'stores a header and sequence; GenBank additionally stores feature and annotation information. '
            'Record accession versions and access dates for reproducibility.',
  'procedure': ['Create a working directory and inspect the Python/Biopython installation.',
                'Inspect UniProt entry P68871; record review status, length, function and cross-references.',
                'Retrieve P68871 from NCBI using Biopython Entrez and save HBB_HUMAN.fasta.',
                'Repeat for P69905, P02088 and P02144; inspect files and count FASTA headers.',
                'Calculate molecular weight, pI and histidine count for the four proteins.'],
  'prelab': ['What distinguishes primary and secondary databases?',
             'How do Swiss-Prot and TrEMBL differ?',
             'Write the general structure of a FASTA record.',
             'What do pwd, ls, cd, mkdir, grep and wc do?',
             'Why cite an accession rather than only a gene name?'],
  'postlab': ['How many amino acids are present in the four retrieved sequences?',
              'Modify the retrieval program to obtain a nucleotide GenBank record.',
              'Which information is present in GenBank but absent from FASTA?',
              'Write a command to count records in a multi-FASTA file.',
              'List two cross-references of P68871 and their purpose.'],
  'viva': ['What is an accession number?',
           'Name the three INSDC partners.',
           'What does a Phred score of 20 mean?',
           'What is the difference between > and >>?',
           'What does SeqIO.parse return?'],
  'materials': 'NCBI Entrez; UniProt; FASTA/GenBank; Linux; Biopython',
  'workflow': 'Use the NCBI/UniProt web interfaces for database retrieval. Record accession, version, '
              'organism, sequence length and access date. Use Biopython Entrez only after setting a valid '
              'email address.',
  'notes': 'Experiment 1 uses P68871 (HBB_HUMAN), P69905 (HBA_HUMAN), P02088 (HBB_MOUSE) and P02144 '
           '(MYG_HUMAN).'},
 {'number': 2,
  'title': 'Implementation of Needleman-Wunsch Global Alignment in Python',
  'aim': 'Implement Needleman–Wunsch, construct the dynamic-programming matrix and obtain an optimal global '
         'alignment by traceback.',
  'outcomes': ['State the global alignment problem and scoring scheme.',
               'Construct a DP matrix and perform traceback.',
               'Recognize co-optimal alignments.'],
  'theory': 'Global alignment aligns two sequences over their entire length and is appropriate when '
            'sequences are of comparable length and related throughout. Each cell is the maximum of diagonal '
            'substitution, vertical gap and horizontal gap transitions. The first row and column are '
            'initialized with cumulative gap scores. Traceback starts at the bottom-right and ends at the '
            'top-left. Time and space complexity are O(mn). Ties can produce multiple optimal alignments; '
            'optimality is conditional on the scoring scheme.',
  'procedure': ['Fill the DP matrix for GATTACA and GCATGCG by hand (match +1, mismatch −1, gap −1).',
                'Run the program and compare the printed matrix with the manual matrix.',
                'Mark the traceback path.',
                'Change the gap score to −2 and record the alignment and score.',
                'Align a short sequence pair assigned by the instructor.'],
  'prelab': ['When is global alignment preferred over local alignment?',
             'How are the first row and column initialized?',
             'Name the three possible moves into a cell.',
             'Compute F(1,1) for G versus G with match +1, mismatch −1 and gap −1.',
             'Why can more than one optimal alignment exist?'],
  'postlab': ['Complete a DP matrix for ACGT and AGT and report all optimal alignments.',
              'Modify the program so end gaps are not penalized.',
              'Plot runtime for random sequences of 100, 500, 1000 and 2000 nt and comment on the trend.'],
  'viva': ['Who proposed global alignment and when?',
           'What is stored in F(i,j)?',
           'Why is one extra row and column required?',
           'What is traceback?',
           'How can memory be reduced if only the score is needed?'],
  'materials': 'Python 3; dynamic programming; global alignment',
  'workflow': 'Run the editable implementation. Compare the DP matrix and traceback with the worked '
              'GATTACA/GCATGCG example. Change one scoring parameter at a time.',
  'notes': 'Workbook worked example: GATTACA versus GCATGCG; match +1, mismatch −1, gap −1. The workbook '
           'reports score 0 and three co-optimal alignments for gap −1.'},
 {'number': 3,
  'title': 'Implementation of Smith-Waterman Local Alignment and Affine Gap Penalties (Biopython)',
  'aim': 'Perform local alignment with Biopython and examine the effect of affine gap penalties.',
  'outcomes': ['Implement the local-alignment recurrence.',
               'Distinguish linear and affine gap models.',
               'Interpret the effect of gap parameters.'],
  'theory': 'Smith–Waterman identifies the highest-scoring pair of subsequences. The recurrence includes '
            'zero, so negative scores are reset. Traceback begins at the highest-scoring cell and stops at '
            'zero. In the affine model, a gap of length k costs open + (k−1)×extend. Opening a gap is '
            "therefore distinguished from extending it; Gotoh's formulation uses additional matrices and "
            'retains O(mn) time.',
  'procedure': ['Copy the global-alignment program and add the local-alignment zero option.',
                'Run the Biopython PairwiseAligner example with gap settings (−2,−2), (−5,−1) and '
                '(−10,−0.5).',
                'Change aligner.mode to global and compare.',
                'Record aligned region, score and number of gaps.'],
  'prelab': ['What modification converts Needleman–Wunsch into Smith–Waterman?',
             'Where does traceback start and stop?',
             'Differentiate linear and affine gap penalties.',
             'Calculate a gap of length 4 with open −10 and extend −0.5.',
             'Give a biological situation in which local alignment is preferable.'],
  'postlab': ['Find the best local alignment between TATAAA and an assigned promoter sequence.',
              'Report all cells sharing the maximum score.',
              'Compare local and global alignments of HBA_HUMAN and MYG_HUMAN.'],
  'viva': ['Who proposed local alignment?',
           'Why is the matrix initialized with zero?',
           'What is an affine gap penalty?',
           'Who reduced affine-gap alignment to O(mn) time?',
           'When would local and global alignments be identical?'],
  'materials': 'Python 3; Biopython PairwiseAligner',
  'workflow': 'Use Biopython PairwiseAligner in local mode. Record gap-open and gap-extension scores '
              'explicitly. Compare aligned subsequences rather than only the score.',
  'notes': 'Workbook worked example uses match +2, mismatch −1 and gap −2; affine gap length 3 with open −5 '
           'and extend −1 costs −7.'},
 {'number': 4,
  'title': 'Pairwise Protein Alignment Using Different Substitution Matrices (BLOSUM62, PAM250)',
  'aim': 'Align two protein sequences with BLOSUM62 and PAM250 and compare the resulting alignments.',
  'outcomes': ['Explain log-odds scoring.',
               'Apply BLOSUM and PAM matrices in pairwise alignment.',
               'Compare alignments rather than raw scores alone.'],
  'theory': 'Protein substitutions are not equally likely. PAM matrices extrapolate accepted substitutions '
            'observed in closely related proteins; BLOSUM matrices are derived from conserved blocks. Higher '
            'PAM numbers and lower BLOSUM numbers are intended for more divergent sequences. Scores from '
            'different matrices are on different scales, so compare identity, gaps and aligned positions as '
            'well as scores.',
  'procedure': ['Keep HBA_HUMAN.fasta and HBB_HUMAN.fasta in the working directory.',
                'Run global alignment with BLOSUM62 and PAM250 using gap open −10 and extension −0.5.',
                'Record score, percent identity and gaps for each matrix.',
                'Locate regions in which the alignments differ.'],
  'prelab': ['What is a substitution matrix?',
             'What does 1 PAM represent?',
             'What does 62 in BLOSUM62 indicate?',
             'What do positive and negative log-odds entries mean?',
             'Why does a tryptophan match score higher than an alanine match?'],
  'postlab': ['Score a ten-residue ungapped alignment by hand with both matrices.',
              'List five positive off-diagonal BLOSUM62 pairs and relate them to side-chain chemistry.',
              'Align a protein pair of your choice and justify the matrix.'],
  'viva': ['What is a log-odds score?',
           'Why are diagonal values unequal?',
           'What is an accepted point mutation?',
           'How were redundant sequences handled in BLOSUM?',
           'Is BLOSUM45 for closer or more distant sequences than BLOSUM80?'],
  'materials': 'Python 3; Biopython; BLOSUM62; PAM250',
  'workflow': 'Use Biopython substitution_matrices.load. Report identity denominator and gaps. Do not '
              'directly compare raw scores from different matrices as if they shared a scale.',
  'notes': 'Workbook example uses HBA_HUMAN and HBB_HUMAN; gap open −10 and extension −0.5.'},
 {'number': 5,
  'title': 'Effect of Matrix and Gap Penalty Selection on Alignment of Divergent and Closely Related '
           'Sequences',
  'aim': 'Evaluate how substitution matrix and gap penalties influence alignments of closely related and '
         'divergent protein pairs.',
  'outcomes': ['Design a controlled comparison of alignment parameters.',
               'Judge alignment quality beyond score and identity.',
               'Relate parameter choice to evolutionary distance.'],
  'theory': 'Closely related sequences tend to give stable alignments, whereas divergent pairs may be '
            'sensitive to parameters. The workbook uses human/mouse β-globin as a close pair and human '
            'β-globin/myoglobin as a divergent pair. Low gap penalties can introduce many short gaps and '
            'inflate identity while reducing the number of residues compared. Coverage, gap number and '
            'functionally important residues should be considered together. Shuffling preserves composition '
            'but disrupts residue order.',
  'procedure': ['Run five matrices (BLOSUM45, BLOSUM62, BLOSUM80, PAM30, PAM250) and three gap settings for '
                'both pairs.',
                'Tabulate representative results.',
                'Inspect at least two alignments with unusual identity or gap values.',
                'Identify a biologically reasonable parameter set for the divergent pair.',
                'Optionally perform a sequence-shuffling comparison.'],
  'prelab': ['Which matrices suit close and distant sequences?',
             'What is the twilight zone of sequence identity?',
             'How do low gap penalties affect percent identity?',
             'Why change one parameter at a time?',
             'Define orthologs and paralogs using globins.'],
  'postlab': ['Repeat the shuffle test for human and mouse β-globin and compare z-scores.',
              'Plot identity against gap-opening penalty for the divergent pair.',
              'Check whether conserved histidines are paired under each parameter set.'],
  'viva': ['Why shuffle sequences rather than replace them with random residues?',
           'What is alignment coverage?',
           'Which globin pair is paralogous?',
           'Why can high identity be misleading?',
           'What is the advantage of changing one parameter at a time?'],
  'materials': 'Python 3; Biopython; substitution matrices; parameter sweep',
  'workflow': 'Run a controlled grid of matrices and gap settings. Keep the sequence pair fixed while '
              'changing scoring parameters. Interpret identity alongside gaps and coverage.',
  'notes': 'Workbook pairs: HBB_HUMAN/HBB_MOUSE (close) and HBB_HUMAN/MYG_HUMAN (divergent).'},
 {'number': 6,
  'title': 'BLAST of a Protein Sequence against the NCBI Database: E-values, Percent Identities and '
           'Alignments',
  'aim': 'Identify homologs of a query protein with blastp and interpret E-values, percent identities and '
         'alignments.',
  'outcomes': ['Perform a blastp search and record parameters.',
               'Interpret bit score, E-value, identity and coverage.',
               'Distinguish sequence similarity from inferred homology.'],
  'theory': 'BLAST is a heuristic local-alignment method. It identifies seed words, extends promising hits '
            'and evaluates statistical significance. E-value is the expected number of alignments with equal '
            'or better score by chance in a search of that size. Lower values indicate greater significance. '
            'Percent identity is measured; homology is an inference of common ancestry and is not a '
            'percentage. Functional transfer requires coverage and domain/residue context.',
  'procedure': ['Open NCBI Protein BLAST and paste HBB_HUMAN or the instructor-assigned protein sequence.',
                'Select Swiss-Prot or refseq_protein and blastp.',
                'Record matrix, word size, gap costs and expect threshold.',
                'Inspect graphic summary, hit table, alignments and taxonomy report.',
                'Record top hits from at least three organisms.',
                'Repeat with BLOSUM45 and compare the hit list.'],
  'prelab': ['Why is BLAST heuristic?',
             'List the three main stages of BLAST.',
             'Define E-value and bit score.',
             'How does database size affect E-value?',
             'What is the difference between identity and query coverage?'],
  'postlab': ['Search with a 20-residue fragment and explain the E-value change.',
              'Restrict the search to Archaea or Bacteria and report findings.',
              'Download and sort the hit table by query coverage.'],
  'viva': ['What does BLAST stand for?',
           'What is a high-scoring segment pair?',
           'Why is low-complexity filtering used?',
           'What does E=1 mean?',
           'Which is comparable across scoring systems, raw score or bit score?'],
  'materials': 'NCBI Protein BLAST; blastp; HBB_HUMAN.fasta',
  'workflow': 'BLAST is an external database search and requires network access. The app provides a direct '
              'NCBI launch link and a results-recording worksheet; it does not fabricate search hits.',
  'notes': 'Record database, program, parameters, date, accession, organism, query cover, identity, bit '
           'score and E-value.'},
 {'number': 7,
  'title': 'BLAST Variants (blastn, blastx, tblastn) and PSI-BLAST',
  'aim': 'Select an appropriate BLAST program for query/database types and detect distant homologs with '
         'PSI-BLAST.',
  'outcomes': ['Select a BLAST program suited to query and database.',
               'Interpret translated searches and reading frames.',
               'Run iterative searches and recognize profile drift.'],
  'theory': 'blastn compares nucleotide with nucleotide; blastp compares protein with protein; blastx '
            'translates a nucleotide query in six frames and searches protein; tblastn searches a translated '
            'nucleotide database with a protein query; tblastx translates both. PSI-BLAST iteratively builds '
            'a position-specific scoring matrix from significant hits. Inclusion of unrelated sequences can '
            'cause profile drift.',
  'procedure': ['Run blastn with the β-globin coding sequence against the core nucleotide database.',
                'Run blastx against Swiss-Prot and record the reading frame.',
                'Run tblastn with β-globin protein against a nucleotide database restricted to a non-human '
                'organism.',
                'Run PSI-BLAST with myoglobin against Swiss-Prot for three iterations.',
                'Record significant hits and newly detected families after each iteration.'],
  'prelab': ['Why can protein-level searches be more sensitive?',
             'What are the six reading frames?',
             'Which program can annotate an uncharacterized cDNA?',
             'What is a PSSM?',
             'What is the PSI-BLAST inclusion threshold?'],
  'postlab': ['Translate the supplied coding sequence in six frames.',
              'Compare blastn and blastx findings.',
              'Describe any evidence of profile drift across PSI-BLAST iterations.'],
  'viva': ['What does blastx translate?',
           'What is the difference between blastx and tblastn?',
           'What is profile drift?',
           'When does PSI-BLAST converge?',
           'Why may mitochondrial genetic codes require care?'],
  'materials': 'NCBI BLAST; blastn; blastx; tblastn; PSI-BLAST; Biopython',
  'workflow': 'Use NCBI BLAST for database searches. The included local six-frame translation exercise is a '
              'coding practice aid and does not replace database searches.',
  'notes': 'Workbook provides a human β-globin coding sequence and a six-frame translation worked example.'},
 {'number': 8,
  'title': 'Multiple Sequence Alignment of Homologous Protein Sequences Using Clustal Omega',
  'aim': 'Align 5–10 homologous protein sequences with Clustal Omega and identify conserved regions.',
  'outcomes': ['Explain progressive alignment and guide trees.',
               'Run Clustal Omega and interpret output.',
               'Identify conserved and variable regions.'],
  'theory': 'MSA aligns three or more sequences. Clustal Omega uses pairwise distances and guide-tree-based '
            'progressive alignment, with scalable profile methods. Early gap-placement errors may persist. '
            'Fully conserved columns and consensus patterns can indicate structural or functional '
            'constraints, but conservation alone does not establish function.',
  'procedure': ['Collect β-globin sequences from human, mouse, cow, horse, chicken and Xenopus; add up to '
                'four more.',
                'Save sequences in a multi-FASTA file with short unique names.',
                'Submit to Clustal Omega using ClustalW output with character counts.',
                'Download alignment, guide tree and percent identity matrix.',
                'Mark fully conserved positions and variable regions.'],
  'prelab': ['What is a multiple sequence alignment?',
             'Why is progressive alignment used?',
             'What is a guide tree?',
             'What does a fully conserved column indicate?',
             'Why use homologous sequences?'],
  'postlab': ['Calculate conserved columns and a sum-of-pairs score.',
              'Compare two regions with different conservation.',
              'Relate a conserved motif to a possible functional constraint, stating evidence limits.'],
  'viva': ['What is the purpose of a guide tree?',
           'Does guide-tree topology equal a phylogenetic tree?',
           'What is a consensus sequence?',
           'What are the limitations of progressive alignment?',
           'Why remove redundant sequences?'],
  'materials': 'Clustal Omega; multi-FASTA; protein homology',
  'workflow': 'Submit a multi-FASTA set to EMBL-EBI Clustal Omega. Download the alignment, guide tree and '
              'identity matrix. Use the local conservation viewer for an initial inspection.',
  'notes': 'Workbook suggests human, mouse, cow, horse, chicken and Xenopus β-globin sequences.'},
 {'number': 9,
  'title': 'MSA Using MUSCLE and Identification of Conserved Residues (Jalview)',
  'aim': 'Align sequences with MUSCLE, compare with Clustal Omega and examine conservation in Jalview.',
  'outcomes': ['Compare two alignment methods on the same data.',
               'Use Jalview to inspect conservation.',
               'Map alignment columns to sequence positions.'],
  'theory': 'MUSCLE builds an initial progressive alignment and refines it iteratively. Jalview displays '
            'alignments with colour schemes and conservation, quality and consensus tracks. Gaps shift '
            'alignment-column numbers relative to residue positions; residue numbers must be counted in the '
            'ungapped reference sequence. Conservation can reflect functional constraints or limited '
            'divergence in the sampled set.',
  'procedure': ['Align the Experiment 8 sequences with MUSCLE and save aligned FASTA.',
                'Open MUSCLE and Clustal Omega alignments in Jalview.',
                'Apply the ClustalX colour scheme and display conservation/consensus.',
                'Identify conserved residues and map alignment columns to ungapped sequence positions.',
                'Compare regions where the two aligners differ.'],
  'prelab': ['What is iterative refinement?',
             'How does consistency-based alignment differ from progressive alignment?',
             'What is a consensus sequence?',
             'Why inspect an MSA visually?',
             'Differentiate identity and conservation.'],
  'postlab': ['Identify five conserved columns and map their residue positions.',
              'Compare MUSCLE and Clustal Omega gap placement.',
              'Inspect whether a conserved residue is near a gap-rich region.'],
  'viva': ['What does Jalview conservation indicate?',
           'Why do alignment and residue coordinates differ?',
           'What is a gap in an MSA?',
           'Can a conserved residue be assumed functional?',
           'Why compare more than one aligner?'],
  'materials': 'MUSCLE; Jalview; Clustal Omega alignment',
  'workflow': 'Use the same input sequences for both aligners. Open both outputs in Jalview and compare '
              'conservation, gap placement and residue numbering.',
  'notes': 'Workbook notes that mature β-globin residue numbering may omit the initial methionine; state the '
           'numbering convention.'},
 {'number': 10,
  'title': 'Profile HMM Searches with HMMER and Pfam Domain Annotation',
  'aim': 'Build a profile HMM from an MSA, search for homologs with HMMER and annotate protein domains using '
         'Pfam.',
  'outcomes': ['Explain match, insert and delete states.',
               'Build and use a profile with HMMER.',
               'Interpret Pfam domain annotation.'],
  'theory': 'A profile HMM represents conserved alignment columns using match, insert and delete states with '
            'position-specific probabilities. hmmbuild constructs a model, hmmsearch searches a sequence '
            'database with a model, and hmmscan searches models with a sequence. Pfam families are '
            'represented by curated profile HMMs and domain coordinates.',
  'procedure': ['Save the MSA as globins.sto or aligned FASTA.',
                'Build a model with hmmbuild globin.hmm globins.sto.',
                'Prepare test FASTA containing globins and at least two unrelated proteins.',
                'Search using hmmsearch --tblout hits.txt globin.hmm test.fasta.',
                'Submit a protein to InterPro and record Pfam domains and coordinates.',
                'Repeat with a multidomain protein.'],
  'prelab': ['What is a profile HMM?',
             'What do match, insert and delete states represent?',
             'Why are position-specific probabilities useful?',
             'What is an HMMER bit score?',
             'What is an independent E-value?'],
  'postlab': ['Compare HMMER hits with BLAST hits.',
              'Annotate a multidomain protein and record domain coordinates.',
              'Explain a case where a profile detects a remote homolog.'],
  'viva': ['What does hmmbuild produce?',
           'Differentiate hmmsearch and hmmscan.',
           'What is Pfam?',
           'What does domain architecture mean?',
           'Why inspect alignment coverage and E-value?'],
  'materials': 'HMMER; Pfam; InterPro; Stockholm alignment',
  'workflow': 'Commands require HMMER installed locally or in a suitable environment. InterPro/Pfam '
              'annotation is performed through the external web service; record database release and '
              'accession.',
  'notes': 'Workbook command: hmmbuild globin.hmm globins.sto; hmmsearch --tblout hits.txt globin.hmm '
           'test.fasta.'},
 {'number': 11,
  'title': 'Construction of a Phylogenetic Tree of 10–20 Species Using the Mitochondrial COI Gene (MEGA)',
  'aim': 'Align mitochondrial COI sequences and construct and interpret phylogenetic trees.',
  'outcomes': ['Prepare a codon-aware COI alignment.',
               'Construct distance-based and likelihood trees.',
               'Interpret topology and branch lengths cautiously.'],
  'theory': 'COI is widely used for animal species comparison and DNA barcoding, although a single gene may '
            'not resolve deep relationships and a gene tree need not equal the species tree. UPGMA assumes a '
            'constant evolutionary rate; neighbour joining permits unequal rates. Maximum likelihood '
            'evaluates trees under an explicit substitution model. Third codon positions can be saturated in '
            'distant vertebrate comparisons.',
  'procedure': ['Retrieve COI coding sequences for 10–20 species and note accessions.',
                'Save sequences in one FASTA file with species names as headers.',
                'In MEGA, align by codons using the vertebrate mitochondrial genetic code where appropriate.',
                'Inspect alignment and remove ambiguous terminal regions if justified.',
                'Construct neighbour-joining and maximum-likelihood trees; record model and settings.',
                'Export trees and interpret topology and branch lengths.'],
  'prelab': ['Why is COI useful for animal comparisons?',
             'What is the difference between UPGMA and neighbour joining?',
             'What is p-distance?',
             'Why use a codon-aware alignment?',
             'What is an outgroup?'],
  'postlab': ['Compare p-distance and Jukes–Cantor corrected distance.',
              'Compare NJ and ML topologies.',
              'Discuss limitations of a single mitochondrial gene.'],
  'viva': ['What is an ultrametric tree?',
           'What assumption does UPGMA make?',
           'What does branch length represent?',
           'Why may third codon positions be saturated?',
           'Why is an outgroup used?'],
  'materials': 'MEGA; NCBI Nucleotide; COI; mitochondrial genetic code',
  'workflow': 'Retrieve sequence accessions from NCBI. Use MEGA for codon-aware alignment and tree '
              'inference. Save model, method, taxa and accession list with the tree.',
  'notes': 'Workbook suggests human, chimpanzee, gorilla, rhesus macaque, mouse, rat, cow, horse, dog, '
           'chicken, Xenopus and zebrafish as practice taxa; use suitable COI records and appropriate '
           'mitochondrial code.'},
 {'number': 12,
  'title': 'Bootstrap Analysis and Tree Visualization (FigTree, iTOL)',
  'aim': 'Assess branch support by bootstrapping and visualize and annotate phylogenetic trees.',
  'outcomes': ['Explain non-parametric bootstrapping.',
               'Read and write Newick trees.',
               'Prepare annotated tree figures.'],
  'theory': 'Bootstrap analysis resamples alignment columns with replacement to create pseudo-replicates of '
            "the original length. A clade's bootstrap value is the percentage of replicate trees containing "
            'it. Support measures repeatability under the data and method; it is not the probability that a '
            'clade is true and does not remove systematic error. Newick encodes nested clades, branch '
            'lengths and optional support values.',
  'procedure': ['Construct NJ and ML trees with 1000 bootstrap replicates (or fewer for ML if needed; record '
                'the number).',
                'Export trees with support values in Newick format.',
                'Open the ML tree in FigTree, root it on the outgroup and display node labels and scale bar.',
                'Upload the tree to iTOL and colour major clades.',
                'Export publication-quality figures with method and support information.'],
  'prelab': ['What is non-parametric bootstrapping?',
             'Why resample columns with replacement?',
             'What does a bootstrap value of 85% mean?',
             'What is Newick format?',
             'Does 70% support prove a clade is correct?'],
  'postlab': ['Compare support values between NJ and ML trees.',
              'Identify weakly supported internal branches.',
              'Annotate major clades and prepare a figure legend.'],
  'viva': ['What does bootstrap support measure?',
           'What is a branch length?',
           'Why report the scale bar?',
           'Does branch rotation change topology?',
           'What are limitations of bootstrap support?'],
  'materials': 'MEGA; FigTree; iTOL; Newick; bootstrap',
  'workflow': 'Use a tree from Experiment 11. Retain the original unrooted/inference output, record rooting '
              'choice and export Newick with support values.',
  'notes': 'Workbook notes ~70% is often used as a rough guideline, not a probability; ultrafast bootstrap '
           'values use a different interpretation.'},
 {'number': 13,
  'title': 'From DNA Sequence to Structure: BLAST Identification, AlphaFold Prediction, PyMOL Visualization '
           'and Structural Alignment',
  'aim': 'Identify the species and gene of a DNA sequence, predict the encoded protein structure and compare '
         'it with an experimental structure.',
  'outcomes': ['Identify a DNA sequence and its encoded protein.',
               'Interpret AlphaFold confidence measures.',
               'Superpose structures and interpret RMSD.'],
  'theory': 'AlphaFold predicts protein structure from amino-acid sequence. pLDDT (0–100) indicates local '
            'confidence; PAE estimates uncertainty in relative residue positions. RMSD summarizes '
            'paired-atom deviations after superposition and is sensitive to flexible termini and domain '
            'motion. A predicted model is not an experimental structure; ligands and biological assemblies '
            'may be absent.',
  'procedure': ['Run blastn and record gene, organism, accession, identity and E-value.',
                'Translate the coding sequence and confirm the protein with blastp.',
                'Submit the protein sequence to AlphaFold Server and download the result archive.',
                'Open the top-ranked model in PyMOL and colour by B-factor/pLDDT.',
                'Obtain an experimental structure (workbook example: fetch 2hhb) and align/superpose.',
                'Record RMSD, atom selection and number of atoms; interpret cautiously.'],
  'prelab': ['What do pLDDT and PAE measure?',
             'What is RMSD?',
             'Why can flexible termini inflate RMSD?',
             'How does PyMOL align differ from super?',
             'Why is a predicted structure not an experimental structure?'],
  'postlab': ['Compare a predicted structure with an experimental PDB structure.',
              'Report RMSD with atom selection and number of atoms.',
              'Inspect whether low-confidence regions coincide with structural differences.'],
  'viva': ['What is the pLDDT range?',
           'What does a high PAE indicate?',
           'What does RMSD measure?',
           'Why may haem be absent from a predicted globin model?',
           "Why does a single chain not represent haemoglobin's α2β2 assembly?"],
  'materials': 'NCBI BLAST; AlphaFold Server; PyMOL; PDB',
  'workflow': 'BLAST and AlphaFold are external services. PyMOL commands can be run locally. Record model '
              'version, confidence metrics, PDB identifier, atom selection and alignment method.',
  'notes': 'Workbook practice coding sequence is the β-globin coding sequence from Experiment 7; '
           'experimental structure example is PDB 2HHB.'}]

MCQ_ANSWERS = {1: ['A stable unique identifier for a database record, often with a version suffix.', 'DDBJ, ENA/EMBL-EBI and GenBank/NCBI.', 'A Phred score of 20 corresponds to an estimated 1% base-call error probability.', '`>` starts a FASTA header; `>>` is not a standard FASTA record delimiter.', 'An iterator yielding parsed sequence records from the file.', 'Primary databases archive submitted experimental sequence data; secondary databases curate or derive information.', 'Swiss-Prot is reviewed and manually curated; TrEMBL is unreviewed and automatically annotated.', 'A header beginning with `>` followed by a sequence on subsequent lines.', 'pwd prints the working directory; ls lists files; cd changes directory; mkdir creates a directory; grep searches text; wc counts lines/words/bytes.', 'An accession identifies a specific record more reliably than a potentially ambiguous gene name.'], 2: ['Needleman and Wunsch (1970).', 'The optimal global-alignment score for prefixes ending at positions i and j.', 'The extra row and column represent alignments involving an empty prefix.', 'Traceback follows predecessor cells to recover an optimal alignment.', 'Use rolling rows to calculate the score with O(min(m,n)) memory.', 'When the sequences are related across their full lengths and are of comparable extent.', 'Initialize the first row and column with cumulative gap penalties.', 'Diagonal (substitution), vertical (gap in one sequence) and horizontal (gap in the other).', 'F(1,1) = max(0+1, -1-1, -1-1) = 1 for a G/G match.', 'Ties between recurrence alternatives can produce multiple equally scoring alignments.'], 3: ['Smith and Waterman (1981).', 'Zero permits negative-scoring local paths to restart, retaining only positive-scoring segments.', 'A gap cost with an opening penalty plus an extension penalty for additional gap positions.', 'Gotoh (1982).', 'When the best local alignment spans both complete sequences and matches the global optimum.', 'The recurrence includes a zero term, preventing negative scores from propagating.', 'Traceback starts at the highest-scoring cell and stops when a zero-valued cell is reached.', 'Linear gaps have a constant per-position cost; affine gaps distinguish opening from extension.', '−10 + 3(−0.5) = −11.5 for a four-residue gap under open + (k−1)×extend.', 'When searching for a conserved domain or motif within longer, otherwise dissimilar sequences.'], 4: ['A score proportional to the log ratio of an observed pair frequency to its chance expectation.', 'Residue self-substitution frequencies differ because amino-acid composition and evolutionary constraints differ.', 'A point mutation that has become established in a population or lineage.', 'Sequences above an identity threshold were clustered and down-weighted to reduce redundancy.', 'BLOSUM45 is intended for more divergent relationships than BLOSUM80.', 'A table assigning scores to aligned amino-acid residue pairs.', 'One accepted amino-acid replacement per 100 residues, in the PAM1 model.', 'Positive values indicate pairs observed more often than expected by chance; negative values indicate less often.', 'Tryptophan is relatively rare and its conserved replacement can be more informative than a common alanine match.', 'The 62 threshold denotes clustering of sequences sharing at least 62% identity when constructing BLOSUM62.'], 5: ['Shuffling preserves amino-acid composition while disrupting residue order, providing a composition-matched null comparison.', 'The fraction or proportion of the query sequence represented in the alignment.', 'Human β-globin and human myoglobin are paralogous members of the globin family.', 'A high identity can be inflated by excessive gaps or a short aligned region, reducing coverage.', 'Changing one parameter at a time helps attribute observed changes to that parameter.', 'BLOSUM80/PAM30 suit closer relationships; BLOSUM45/PAM250 suit more divergent relationships.', 'The low-identity range where sequence similarity alone gives uncertain homology inference.', 'Low gap penalties can introduce more gaps and may inflate identity among the remaining aligned pairs.', 'Orthologs diverged through speciation; paralogs arose through gene duplication.', 'Use the same sequence pair and hold other settings constant while changing one parameter.'], 6: ['Basic Local Alignment Search Tool.', 'A locally aligned segment pair with a score above a threshold.', 'It masks compositionally biased regions that can produce misleading chance matches.', 'An E-value of 1 means about one alignment with that score or better is expected by chance in a search of that size.', 'Bit score is normalized and more comparable across scoring systems than raw score.', 'BLAST uses seed-and-extend heuristics to search large databases efficiently rather than exhaustive dynamic programming.', 'Seed-word detection, extension of promising hits and statistical evaluation.', 'The expected number of chance alignments with an equal or better score; bit score is a normalized alignment score.', 'For the same bit score, a larger database/search space generally produces a larger E-value.', 'Identity is the fraction of identical aligned residues; query coverage is the fraction of the query included in the alignment.'], 7: ['blastx translates a nucleotide query in six reading frames and searches a protein database.', 'blastx translates a nucleotide query; tblastn searches a translated nucleotide database with a protein query.', 'Profile drift is progressive corruption of a PSI-BLAST profile by inclusion of unrelated sequences.', 'When no additional sequences meeting the inclusion threshold are added, or the iteration limit is reached.', 'Mitochondria can use genetic codes that differ from the standard nuclear code.', 'Protein conservation can persist after synonymous nucleotide substitutions reduce nucleotide-level similarity.', 'Three reading frames on each of the two DNA strands.', 'blastx is commonly used to search a nucleotide/cDNA query against a protein database.', 'A position-specific scoring matrix (PSSM) records residue preferences at each alignment position.', 'It is the score/E-value criterion used to include hits in the profile for the next iteration.'], 8: ['A guide tree determines the order in which sequences or profiles are progressively aligned.', 'No; it is a computational guide for alignment order and is not automatically a phylogenetic inference.', 'A residue or character summary representing the most frequent state at each alignment position.', 'Early alignment errors can be propagated because later steps generally do not revisit all earlier decisions.', 'Redundant sequences can overweight closely related groups and bias the apparent conservation pattern.', 'An arrangement of three or more homologous sequences with gaps inserted to maximize correspondence.', 'Progressive alignment builds an MSA by repeatedly aligning sequences or profiles following a guide tree.', 'A tree used to determine the order of progressive alignment.', 'The same residue occurs in all sequences at that alignment column, with no gaps.', 'Homology supports meaningful positional comparison and interpretation of conserved sites.'], 9: ['The degree to which an alignment column is conserved across the included sequences.', 'Alignment columns include gaps; ungapped residue numbering counts only residues in an individual sequence.', 'A placeholder representing an insertion/deletion relative to other aligned sequences.', 'No; conservation is evidence to investigate, but function requires additional biological evidence.', 'Different algorithms and objectives can produce different alignments, so agreement increases confidence.', 'Repeatedly revising an alignment to improve an objective score or consistency.', 'It uses information from pairwise alignments to improve positional consistency across sequences.', 'A residue or character summary representing the most frequent state at each alignment position.', 'Visual inspection reveals gaps, conserved motifs, suspicious regions and alignment artefacts.', 'Identity counts exact matches; conservation can also include chemically similar substitutions.'], 10: ['A profile hidden Markov model built from a multiple sequence alignment.', 'hmmsearch compares a query profile HMM against a sequence database; hmmscan compares sequences against a profile-HMM database.', 'A curated collection of protein families and domains represented by profile HMMs.', 'The combination, order and arrangement of domains within a protein.', 'A strong score can be misleading if only a small part of the query is covered.', 'A probabilistic model representing position-specific patterns in a sequence family.', 'Match states represent consensus positions; insert states model insertions; delete states model deletions.', 'Position-specific probabilities capture conserved and variable positions across a family.', 'A log-odds measure of how well a sequence matches a profile relative to a null model.', 'It estimates the expected number of false positives with a score at least as high in the search space.'], 11: ['COI is a mitochondrial protein-coding marker with broad reference coverage and useful variation for animal identification.', 'UPGMA assumes a constant evolutionary rate (molecular clock); neighbour joining does not require ultrametricity.', 'The amount of inferred evolutionary change along a tree edge under the selected model or distance.', 'Multiple substitutions at the same sites can obscure historical changes and reduce phylogenetic signal.', 'An outgroup roots the tree and helps infer the direction of divergence.', 'COI is widely used as an animal DNA barcode and often has suitable interspecific variation.', 'UPGMA is a clock-based clustering method; neighbour joining builds a distance tree without the strict clock assumption.', 'The proportion of compared sites that differ between two sequences.', 'It preserves reading-frame homology and helps avoid aligning codons out of register.', 'A taxon outside the ingroup used to root and orient a phylogenetic tree.'], 12: ['The frequency with which a clade appears in trees inferred from bootstrap-resampled datasets.', 'The inferred amount of evolutionary change represented by an edge under the chosen model or distance.', 'It indicates the scale of branch lengths and allows readers to interpret evolutionary distances.', 'No; rotating branches around a node changes display order, not the underlying topology.', 'Bootstrap support depends on data, model and sampling and is not a direct probability that a clade is true.', 'A resampling method that repeatedly samples alignment columns with replacement.', 'Sampling columns with replacement creates replicate alignments of the original length while reflecting site-sampling variation.', 'The clade was recovered in 85% of the bootstrap replicate trees.', 'A text representation of a tree using nested parentheses and labels.', 'No; it is a measure of repeatability under resampling, not proof of correctness.'], 13: ['A confidence score from 0 to 100 for local predicted structure accuracy.', 'High predicted aligned error indicates greater uncertainty in the relative placement of the compared residues or regions.', 'The root-mean-square deviation between corresponding atomic coordinates after superposition.', 'The prediction may not include cofactors or ligands unless they are explicitly modelled.', 'A single chain omits the biological quaternary assembly formed by two alpha and two beta subunits.', 'pLDDT estimates local confidence; PAE estimates uncertainty in relative positioning of residue pairs or regions.', 'Root-mean-square deviation, a measure of coordinate differences between matched atoms after alignment.', 'Flexible or poorly resolved termini can adopt different conformations and disproportionately increase RMSD.', 'align performs sequence-guided structural alignment; super uses a different structural matching procedure.', 'A predicted model is a computational hypothesis, whereas an experimental structure is derived from measurements.']}

MCQ_ANSWERS = {1: ['A stable unique identifier for a database record.', 'DDBJ, ENA/EMBL-EBI and GenBank/NCBI.', 'A 1% estimated base-call error probability.', '`>` starts a FASTA header; `>>` is not a standard FASTA delimiter.', 'An iterator yielding parsed sequence records.', 'Primary databases archive submitted data; secondary databases curate or derive information.', 'Swiss-Prot is reviewed/manual; TrEMBL is unreviewed/automatic.', 'A `>` header followed by nucleotide or amino-acid sequence.', 'pwd shows location; ls lists; cd changes directory; mkdir creates; grep searches; wc counts.', 'An accession identifies a specific record more reliably than a gene name.'], 2: ['Needleman and Wunsch (1970).', 'The optimal score for prefixes ending at positions i and j.', 'The extra row and column represent empty sequence prefixes.', 'Following predecessor cells to recover an optimal alignment.', 'Use rolling rows to reduce score-only memory to O(min(m,n)).', 'When sequences are related across their full lengths and are comparable in extent.', 'Cumulative gap penalties.', 'Diagonal, vertical and horizontal transitions.', 'F(1,1)=max(1,-2,-2)=1 for a G/G match.', 'Ties between recurrence alternatives can produce co-optimal alignments.'], 3: ['Smith and Waterman (1981).', 'Zero allows a local alignment to restart after negative-scoring paths.', 'A gap-opening cost plus a gap-extension cost for additional positions.', 'Gotoh (1982).', 'When the best local alignment spans both complete sequences and equals the global optimum.', 'Adding zero to the recurrence so negative paths do not propagate.', 'Traceback starts at the highest-scoring cell and stops at zero.', 'Linear gaps have a constant per-position cost; affine gaps distinguish opening and extension.', '−10 + 3(−0.5) = −11.5.', 'When searching for a conserved domain within longer, dissimilar sequences.'], 4: ['A log ratio of observed residue-pair frequency to its chance expectation.', 'Residue self-substitution frequencies differ due to composition and evolutionary constraints.', 'A point mutation that has become established in a population or lineage.', 'Similar sequences were clustered and down-weighted to reduce redundancy.', 'BLOSUM45 is intended for more divergent relationships than BLOSUM80.', 'A table assigning scores to aligned amino-acid pairs.', 'One accepted amino-acid replacement per 100 residues in the PAM1 model.', 'Positive means more frequent than chance; negative means less frequent.', 'A conserved tryptophan match can be more informative because tryptophan is rare.', 'The 62 threshold refers to clustering sequences sharing at least 62% identity.'], 5: ['Shuffling preserves composition but disrupts residue order.', 'The fraction of the query represented in the alignment.', 'Human β-globin and human myoglobin are paralogous globins.', 'High identity can be inflated by excessive gaps or short aligned regions.', 'Changing one parameter at a time helps attribute effects to that parameter.', 'BLOSUM80/PAM30 suit close pairs; BLOSUM45/PAM250 suit distant pairs.', 'The low-identity range where similarity alone gives uncertain homology inference.', 'Low gap penalties may introduce more gaps and inflate identity among aligned pairs.', 'Orthologs diverge by speciation; paralogs arise by gene duplication.', 'Hold sequences and other settings constant while changing one parameter.'], 6: ['Basic Local Alignment Search Tool.', 'A locally aligned segment pair with a score above a threshold.', 'It masks biased regions that can create misleading chance matches.', 'About one alignment with that score or better is expected by chance.', 'Bit score is normalized and more comparable across scoring systems.', 'BLAST uses seed-and-extend heuristics instead of exhaustive dynamic programming.', 'Seed detection, extension and statistical evaluation.', 'The expected number of chance alignments; bit score is normalized score.', 'A larger database generally gives a larger E-value for the same bit score.', 'Identity is identical aligned residues; coverage is the fraction of query aligned.'], 7: ['blastx translates a nucleotide query in six reading frames and searches protein sequences.', 'blastx translates a nucleotide query; tblastn searches translated nucleotide database with protein query.', 'Profile drift is corruption of a PSI-BLAST profile by unrelated included sequences.', 'When no additional hits pass the inclusion threshold or the iteration limit is reached.', 'Mitochondria may use genetic codes different from the standard nuclear code.', 'Protein conservation can persist after synonymous substitutions reduce nucleotide similarity.', 'Three frames on each of two DNA strands.', 'blastx searches a protein database with six-frame translations of a nucleotide query.', 'A position-specific scoring matrix records residue preferences at each position.', 'The criterion for including hits in the next PSI-BLAST profile.'], 8: ['A guide tree determines the order in which sequences/profiles are progressively aligned.', 'No; it guides alignment order and is not automatically a phylogenetic inference.', 'A summary of the most frequent residue at each alignment position.', 'Early alignment errors can propagate through later progressive steps.', 'Redundant sequences can overweight closely related groups.', 'An arrangement of three or more homologous sequences with gaps to maximize correspondence.', 'Progressive alignment repeatedly aligns sequences or profiles using a guide tree.', 'A tree used to determine progressive alignment order.', 'The same residue occurs in all sequences at that column, without gaps.', 'Homology supports meaningful positional comparison of conserved sites.'], 9: ['The degree of conservation in an alignment column.', 'Alignment columns include gaps; ungapped residue numbering counts only residues.', 'A placeholder representing an insertion or deletion relative to other sequences.', 'No; conservation is evidence to investigate, not proof of function.', 'Different algorithms can produce different alignments; comparison assesses robustness.', 'Repeatedly revising an alignment to improve an objective or consistency score.', 'It uses pairwise alignment information to improve positional consistency.', 'The most frequent residue or character at each alignment position.', 'Visual inspection reveals gaps, motifs and alignment artefacts.', 'Identity counts exact matches; conservation also includes similar substitutions.'], 10: ['A profile hidden Markov model built from a multiple sequence alignment.', 'hmmsearch searches a sequence database with a profile; hmmscan searches a profile database with a sequence.', 'A curated protein family/domain resource represented by profile HMMs.', 'The combination, order and arrangement of domains in a protein.', 'A strong score can be misleading if query coverage is low.', 'A probabilistic model representing position-specific patterns in a family.', 'Match, insert and delete states model consensus positions, insertions and deletions.', 'They capture position-specific conserved and variable patterns.', 'A log-odds measure of sequence-profile match relative to a null model.', 'The expected number of false positives with a score at least as high.'], 11: ['COI is a mitochondrial protein-coding marker with broad reference coverage for animal identification.', 'UPGMA assumes a constant evolutionary rate; neighbour joining does not require ultrametricity.', 'The inferred evolutionary change represented by a tree edge.', 'Repeated substitutions can obscure historical changes at a site.', 'An outgroup roots the tree and helps infer divergence direction.', 'COI is widely used as an animal DNA barcode.', 'UPGMA is clock-based; neighbour joining does not require a strict clock.', 'The proportion of compared sites that differ.', 'It preserves reading-frame homology and codon correspondence.', 'A taxon outside the ingroup used to root the tree.'], 12: ['The frequency a clade appears in bootstrap-resampled trees.', 'The inferred amount of evolutionary change represented by an edge.', 'It indicates the scale of branch lengths and evolutionary distances.', 'No; rotation changes display order, not topology.', 'Support depends on data, model and sampling; it is not a probability of truth.', 'Repeated resampling of alignment columns with replacement.', 'It creates replicate alignments of the original length while reflecting site-sampling variation.', 'The clade was recovered in 85% of bootstrap replicate trees.', 'A text representation of a tree using nested parentheses and labels.', 'No; it measures repeatability under resampling, not proof.'], 13: ['A local-structure confidence score from 0 to 100.', 'High PAE indicates greater uncertainty in relative placement of residues or regions.', 'Root-mean-square deviation between corresponding coordinates after superposition.', 'The prediction may omit cofactors or ligands unless explicitly modelled.', 'A single chain omits the α2β2 quaternary assembly.', 'pLDDT estimates local confidence; PAE estimates uncertainty in relative positioning.', 'Root-mean-square deviation of matched atomic coordinates after alignment.', 'Flexible termini can differ and disproportionately increase RMSD.', 'align uses sequence-guided structural alignment; super uses structural matching.', 'A predicted model is computational; an experimental structure is measurement-derived.']}
