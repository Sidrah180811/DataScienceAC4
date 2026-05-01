import seaborn as sns 
import matplotlib.pyplot as plt

data = sns.load_dataset("tips")

print (data.info())

sns.set_style("darkgrid")
plt.figure()
sns.scatterplot(x="total_bill",y= "tip", data = data)
plt.title("tips vs total bill")
plt.show()

plt.figure()
sns.countplot(x="size", data = data)
plt.title("Count plot")
plt.show()
