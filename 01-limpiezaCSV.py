import pandas as pd

dataframe = pd.read_csv("employee_productivity.csv")


# exploracion inicial:

#print(dataframe.info())
#print(dataframe.describe())
#print(dataframe.columns)

#Buscamos datos nulos 
print(dataframe.isnull())


# Datos faltantes en "Satisfaction"
print(dataframe["Satisfaction"].isnull())

print(dataframe["Satisfaction"].isnull().sum())

print(dataframe.duplicated())



#Elimino ProductivityIndex para volver a crearlo

dataframe.drop(columns=["ProductivityIndex"], inplace=True)

dataframe.to_csv("employeeCorregido.csv")

print(dataframe)

# Creo la columna ProductivityIndex

dataframe["ProductivityIndex"] = (dataframe["PerformanceScore"] + dataframe["Satisfaction"]*10) / dataframe["HoursPerWeek"]

print(dataframe)

dataframe["ProductivityIndex"].describe()

dataframe.to_csv("employeeCorregido.csv")

print(dataframe)

#dataframe["ProductivityIndex"] = (dataframe["ProductivityIndex"].astype(str).str.replace(".", ","))

dataframe.to_csv("employeeCorregido.csv")
print(dataframe)