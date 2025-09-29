import pandas as pd # importing pandas to this code

# Read CSV file and create Dataframe
df = pd.read_csv("notas_alunos.csv") 

# Selecting all subjects columns except student name
materias = df.drop(columns='Aluno')

# Compute GPA by converting grades to 0-4 scale
df["GPA"] = materias.mean(axis=1) * 0.4 

# Create a new column with formatted GPA 
df["GPA_formatada"] = df["GPA"].round(2).astype(str) + " GPA"

# Printning student name and formatted GPA columns
print(df[["Aluno","GPA_formatada"]])