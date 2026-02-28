import pandas as pd
df = pd.read_csv('part1_employees.csv')

resp1=df.loc[(df["dept"]=="Eng")&(df["perf_score"]>=0.85), ["emp_id", "name", "city", "perf_score", "salary_mxn"]]
resp1

resp2 = df.iloc[3:8,[0,1,5,6]]
resp2

resp3 = df.query("city in ['CDMX', 'GDL'] and warnings == 0 and absences <= 1")[['emp_id', 'name', 'city', 'warnings', 'absences']]

resp4 = df.agg({
    "salary_mxn" : "mean",
    "perf_score": "mean",
    "warnings": "sum"
    })
resp4

resp5 = (df.groupby("dept").agg(empleados = ("dept", "count"), salario_promedio = ("salary_mxn", "mean"), perf_promedio = ("perf_score", "mean")).sort_values("salario_promedio", ascending=False))

resp5
