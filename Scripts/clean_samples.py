import pandas as pd
import numpy as np
from Bio import SeqIO
import re
from calendar import month_abbr
import argparse

p = argparse.ArgumentParser()
p.add_argument("--input", required=True)
p.add_argument("--output", required=True)

a = p.parse_args()

messy_samples = pd.read_csv(a.input)
cleaned_samples = messy_samples.copy()
cleaned_samples['sample_id'] = messy_samples['sample_id'].str.upper().str.replace('-','')
cleaned_samples[['first_initial','last_name']] = messy_samples['patient_name'].str.upper().str.extract(r'(\w)\. (\w+)')
cleaned_samples['sex'] = messy_samples['sex'].str.upper().str.extract(r'^(\w)').fillna('U')

month_to_num = {m:i for i,m in enumerate(month_abbr)}
messy_samples['year'] = messy_samples['dob'].str.extract(
    r'(\/[0-9]{4}$|^[0-9]{4}|\-[0-9]{4}$|\.[0-9]{2}$)').replace(r'[\.\-\/]','',regex=True).astype('int')
messy_samples['year'] = messy_samples['year'].apply(lambda x: 1900+x if x<1000 and x>26 else 2000+x if x<1000  else x)
messy_samples['month'] = messy_samples['dob'].str.extract(
r'(^[0-9]{2}\/|\-[0-9]{2}\-|\-\w{3}\-|^[0-9]{2}\.)').replace(r'[\.\-\/]','',regex=True).replace(month_to_num)
messy_samples['day'] = messy_samples['dob'].str.extract(
    r'(\/[0-9]{2}\/|\-[0-9]{2}$|^[0-9]{2}\-|\.[0-9]{2}\.)').replace(r'[\.\-\/]','',regex=True)
cleaned_samples['birthdate'] = pd.to_datetime(messy_samples[['year','month','day']])

cleaned_samples['enrollment_site'] = 'Site_' + messy_samples['enrollment_site'].str.upper().str.extract(r'SITE[_\-\s]*(\w)')
cleaned_samples['glucose_value'] = messy_samples['glucose_value'].str.extract('([0-9]+.?[0-9]*)').astype('float')
cleaned_samples['glucose_unit'] = messy_samples['glucose_unit'].str.lower()
cleaned_samples['glucose_value_mg/dl'] = cleaned_samples.apply(lambda x: x['glucose_value']*18 if x['glucose_unit']=='mmol/l' else x['glucose_value'],axis=1)
cleaned_samples['Re-draw requested'] = messy_samples['notes'] == 're-draw requested'
cleaned_samples = cleaned_samples[['sample_id','first_initial','last_name','sex','birthdate','enrollment_site','glucose_value_mg/dl','Re-draw requested']]

cleaned_samples.to_csv(a.output,index=False,sep='\t')
