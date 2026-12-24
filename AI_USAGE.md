AI Model: Gemini
Prompt: I'm working on a snakemake pipeline but got this error-- 
!{sys.executable} -m snakemake --cores 1 --config samples_file=messy_sample_file,cohort_file 
Wildcards in input files cannot be determined from output files: (rule all, line 1, 
...)
'samples_file' rule all:
 input:
 samples="Raw_Data/{samples_file}.csv",
 cohort="Raw_Data/{cohort_file}.db",
Here's the current snakefile
[code excerpt]
What does this error mean and what are possible fixes.
Result: I found out that to pass config values you need to use config["key"] and that arguments
should be separated by a space not a comma. The error resolved after these fixes

AI Model: Gemini
Prompt: I want to combine a plotly figure with a pandas dataframe table into one html page
Result: Returned a simple function is able to write an html with both figure and table. 
Originally the two figures were stacked on top, so another prompt was used to get them side by side.
