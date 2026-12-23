Lab 5: Scalable Analysis Workflow

# Set up

## Prerequisites
- Python (Sqlite3 is included by default)
- Jupyter Notebook
- Pandas

## Steps
1. Clone this repository into your desired directory using the terminal
```
git clone https://github.com/abc121998/lab5
```
2. Run this command to move to the cloned directory in the terminal
```
cd lab5
```
3. Create Virtual Environment in terminal
```
mamba env create -f environment.yml
```
4. Activate Environment. You can now run the lab4_analysis jupyter notebook.
```
mamba activate lab5
jupyter notebook lab4_anaylsis.ipynb
```

# Data 

## Required Input
- raw_data/cohort.db

# Results


## Output Files
- lab4_gene_mutation_count_table.tsv
- lab4_metatable.tsv




Tasks
Define the pipeline as a DAG using Snakemake or Nextflow (your choice) with at least these stages:
Clean messy_samples.csv → structured samples table (reuses/extends Lab 3 regex logic)
Query cohort.db → patient feature table (reuses/extends Lab 4 SQL)
Merge the two into one combined analytic table
Produce a summary report (a rendered notebook or a simple figure + text summary) from the combined table
Make each rule/process declare its real inputs and outputs — no step should silently depend on files not declared to the workflow engine.
Prove it's re-runnable and scalable:
Run the full pipeline from a clean state (delete outputs, re-run).
Change one upstream input and show that only the affected downstream steps re-run (not everything) — take a screenshot or paste console output showing this.
Document AI assistance used in writing the workflow rules (Snakemake/Nextflow syntax is a common place students use AI help — that's fine, just declare it).
Deliverable
A link to your GitHub repository — see the labs overview for how to submit and the repo/README requirements shared across all labs (public repo, README.md, AI_USAGE.md, reproducible structure as in Lab 1).

Your repo should contain:

Your Snakefile (or Nextflow main.nf + config), with usage notes in README.md (the exact commands for a clean run and a partial re-run)
Evidence of a full clean run and a partial re-run (screenshot image or pasted console output), saved as a file in the repo (e.g. evidence/ or logs/)
The final combined table and summary report
