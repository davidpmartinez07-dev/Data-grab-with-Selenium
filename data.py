import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data.csv")


df.fillna('TOTAL',inplace=True)

df_output=df[["Repairer","Repair Q'ty"]]

print(df_output)


plt.bar(x=df_output['Repairer'],height=df_output["Repair Q'ty"])
plt.xticks(df_output['Repairer'], fontsize=5)  # X-axis labels
plt.show()  