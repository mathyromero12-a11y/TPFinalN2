import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataframe = pd.read_csv("employeeCorregido.csv")

#Calcular promedios de productividad por departamento.

rendimiento_por_departamento = dataframe.groupby("Department")["ProductivityIndex"].mean()
print(rendimiento_por_departamento)

#Comparar rendimiento entre trabajadores remotos y presenciales.

rendimiento_entre_trabajadores = dataframe.groupby("RemoteWork")["ProductivityIndex"].mean()
print(rendimiento_entre_trabajadores)

#Ver relación entre ausencias y rendimiento.
corr = dataframe.corr(numeric_only=True)
relacion = corr.loc["Absences", "PerformanceScore"]
print(relacion)


sns.heatmap(corr, annot=True, cmap="YlGnBu")
plt.savefig("Relacion entre ausencias y rendimiento")
plt.show()



