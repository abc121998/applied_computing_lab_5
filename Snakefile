import sys

rule all:
    input:
        samples=f"Processed_Data/{config['samples_file']}_cleaned.tsv",
        cohort=f"Processed_Data/gene_mutation_count_table.tsv",
        cohort_report="gene_mutations_by_sex.html",
        samples_report="sample_glucose_levels_by_sex.html",


rule clean_samples:
    input:
        f"Raw_Data/{config['samples_file']}.csv",
    output:
        f"Processed_Data/{config['samples_file']}_cleaned.tsv",
    shell:
        "{sys.executable} Scripts/clean_samples.py --input {input} --output {output}"

rule query_db:
    input:
        f"Raw_Data/{config['cohort_file']}.db",
    output:
        f"Processed_Data/gene_mutation_count_table.tsv",
    shell:
        "{sys.executable} Scripts/query_db.py --input {input} --output {output}"

rule cohort_by_sex_report:
    input:
        f"Processed_Data/gene_mutation_count_table.tsv",
    output:
        f"gene_mutations_by_sex.html"
    shell:
        "{sys.executable} Scripts/report.py --input {input} --output {output}"

rule samples_by_sex_report:
    input:
         f"Processed_Data/{config['samples_file']}_cleaned.tsv",
    output:
         f"sample_glucose_levels_by_sex.html",
    shell:
        "{sys.executable} Scripts/report.py --input {input} --output {output}"