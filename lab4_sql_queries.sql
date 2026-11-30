-- Query for Mutation Count Per Patient Per Gene (Version 1: doesn't consider missing mutations)
select p.patient_id, g.gene_symbol, count(mutation_id) as [active_mutation_count]
from patients as p join samples as s on s.patient_id = p.patient_id
join mutations as m on m.sample_id = s.sample_id and m.gene_symbol in ('TP53','KRAS','EGFR','STK11','KEAP1') and m.variant_classification != 'Silent'
join genes as g on g.gene_symbol= m.gene_symbol
group by p.patient_id, g.gene_symbol

-- Query for Mutation Count Per Patient Per Gene (Version 2: if a patient doesn't have the mutation = 0)
select p.patient_id, g.gene_symbol, count(mutation_id) as [active_mutation_count]
from (select * from genes where gene_symbol in ('TP53','KRAS','EGFR','STK11','KEAP1')) as g cross join patients as p
left join samples as s on s.patient_id = p.patient_id
left join mutations as m on g.gene_symbol= m.gene_symbol and m.sample_id = s.sample_id and m.variant_classification != 'Silent'
group by p.patient_id, g.gene_symbol

--Query for Patient Count Per Source Site Per Tumor Stage (Version 1: drop 0 counts)
select  tissue_source_site,(case when stage is null then 'Unknown' else stage end) as [stage],
count(distinct p.patient_id) as [patient_count]
from patients as p join samples as s on s.patient_id = p.patient_id
group by tissue_source_site,stage

--Query for Patient Count Per Source Site Per Tumor Stage (Version 1: counts for all possible sites and all possible tumor stages)
select  groups.tissue_source_site,groups.stage, coalesce(patient_count,0) as [patient_count]
from ((select distinct stage from patients) cross join (select distinct tissue_source_site from samples)) as groups
     left join (select  tissue_source_site,stage,count(*) as [patient_count]
from patients as p join samples as s on s.patient_id = p.patient_id
group by tissue_source_site,stage) as counts on groups.tissue_source_site = counts.tissue_source_site
    and groups.stage = counts.stage