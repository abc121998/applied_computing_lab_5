# Set up

## Prerequisites
- Python (Sqlite3 is included by default)
- Jupyter Notebook
- Pandas

## Steps
1. Clone this repository into your desired directory using the terminal
```
git clone https://github.com/abc121998/lab4
```
2. Run this command to move to the cloned directory in the terminal
```
cd lab4
```
3. Create Virtual Environment in terminal
```
mamba env create -f environment.yml
```
4. Activate Environment. You can now run the lab4_analysis jupyter notebook.
```
mamba activate lab4
jupyter notebook lab4_anaylsis.ipynb
```

# Data 
The Lung Adenocarcinoma dataset is from TCGA, PanCancer Atlas available on the cBioPortal for Cancer Genomics
Patient, sample, and mutation data was pulled into a small sqlite database with 4 tables on  10/19/2026. 

## Required Input
- raw_data/cohort.db

# Results
A patientxsamplesxmutations feature table was created for five mutated gene counts. Querying, cleaning, aggregating, 
and exporting the feature table was all done in a single notebook. Detailed steps and analytic notes can all be
found in that notebook. The metadata table was exported as well. The queries used were also copied into a
SQL file for clarity. 

## Output Files
- lab4_gene_mutation_count_table.tsv
- lab4_metatable.tsv

