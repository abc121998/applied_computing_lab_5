import sys

rule all:
    input:
        samples=f"Processed_Data/{config['samples_file']}_cleaned.tsv",
        cohort=f"Processed_Data/gene_mutation_count_table.tsv",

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
