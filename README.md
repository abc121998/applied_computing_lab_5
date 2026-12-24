Lab 5: Scalable Analysis Workflow

# Set up

## Prerequisites
- Python (Sqlite3 is included by default)
- Pandas
- Snakemake
- Plotly

## Steps
1. Clone this repository into your desired directory using the terminal
```
git clone https://github.com/abc121998/applied_computing_lab_5
```
2. Run this command to move to the cloned directory in the terminal
```
cd applied_computing_lab_5
```
3. Create Virtual Environment in terminal
```
mamba env create -f environment.yml
```
4. Activate Environment
```
mamba activate lab5
```
5. Run SnakeMake Pipeline (full run)
```
snakemake --cores 1 --config samples_file=messy_samples cohort_file=cohort
```
6. Run SnakeMake Pipeline (partial run)
```
snakemake --cores 1 --config samples_file=messy_samples_for_partial_run cohort_file=cohort
```
