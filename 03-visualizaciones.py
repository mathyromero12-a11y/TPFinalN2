import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataframe = pd.read_csv("employeeCorregido.csv")

#sns.violinplot() comparando productividad por tipo de trabajo.

plt.figure()
sns.violinplot(x="RemoteWork", y="ProductivityIndex", data=dataframe)
plt.title("Productividad por tipo de trabajo")
plt.xlabel("RemoteWork")
plt.ylabel("ProductivityIndex")
plt.savefig("Violinplot por tipo de trabajo")

print(dataframe)

#sns.barplot() de productividad promedio por departamento.
plt.figure()

sns.barplot(x="Department", y="ProductivityIndex", data=dataframe)
plt.title("Productividad promedio por Departamento")
plt.xlabel("Departamento")
plt.ylabel("Productividad")
plt.savefig("Barplot promedio por departamentos")
plt.show()

#sns.scatterplot() entre satisfacción y performance.
plt.figure()
sns.scatterplot(data=dataframe, x="PerformanceScore", y="Satisfaction")
plt.xlabel("Performance")
plt.ylabel("Satisfacción")
plt.savefig("Satisfaccion y performance")
plt.show()

