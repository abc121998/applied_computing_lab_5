import sqlite3
import pandas as pd
import argparse

p = argparse.ArgumentParser()
p.add_argument("--input", required=True)
p.add_argument("--output", required=True)

a = p.parse_args()

con = sqlite3.connect(a.input)
patients = pd.read_sql("SELECT * FROM patients", con)
samples = pd.read_sql("SELECT * FROM samples", con)
mutations = pd.read_sql("SELECT * FROM mutations", con)
patients_x_samples = patients.merge(samples,on='patient_id')

gene_symbols = ['TP53','KRAS','EGFR','STK11','KEAP1']
gene_mutation_count_query = """
select p.patient_id, g.gene_symbol, count(mutation_id) as [active_mutation_count]
from patients as p join samples as s on s.patient_id = p.patient_id
join mutations as m on m.sample_id = s.sample_id and m.gene_symbol in ('TP53','KRAS','EGFR','STK11','KEAP1') and m.variant_classification != 'Silent'
join genes as g on g.gene_symbol= m.gene_symbol
group by p.patient_id, g.gene_symbol
"""
gene_mutation_counts = pd.read_sql(gene_mutation_count_query, con)

gene_mutation_pivot = gene_mutation_counts.pivot(index='patient_id',columns='gene_symbol',values='active_mutation_count')
patients_w_gene_mutation_counts = patients_x_samples.merge(gene_mutation_pivot,on='patient_id',how='left')

selected_cols = ['patient_id','sex','age_at_diagnosis','stage','tissue_source_site','tmb_nonsynonymous','EGFR','KEAP1','KRAS','STK11','TP53']
gene_mutation_feature_df = patients_w_gene_mutation_counts[selected_cols]
gene_mutation_feature_df[['sex','stage']] = gene_mutation_feature_df[['sex','stage']].fillna('unknown')
gene_mutation_feature_df[gene_symbols] = patients_w_gene_mutation_counts[gene_symbols].fillna(0)

gene_mutation_feature_df.to_csv(a.output,index=False,sep='\t')
