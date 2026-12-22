EXPERIMENTS = [{'number': 1,
  'title': 'Introduction to the Bioinformatics Lab: Linux, Python, Biopython and NCBI/UniProt Databases',
  'aim': 'Become familiar with basic Linux commands, the Python/Biopython environment and retrieval of '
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
