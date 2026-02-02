'''Trasformo dizionario in DataFrame'''  

#import pandas as pd

##data = { 'Name': ['Alice','Bob','Charlie'],'Age':[25,30,35],'Gender':['F','M','N']}
#df = pd.DataFrame(data)
#print(df)
#print(data)

'''Metodi DataFrame :
df.head (prime righe )
df.tail (ultime righe)
df.info (riepilogo)'''


'''Series: è unidimensionale, solo colonne, object è una stringa'''
#age_series = pd.Series([25, 30, 35], index=['Alice', 'Bob', 'Charlie'])
#print(age_series)

'''Importare un file CSV: pd.read_csv'''

'''Selezione dati:
df.('Age') = isola la colonna age'''

'''Gestione valore nulli:
drop.na (inplace): butta tutte le colonne 
fill.na () inserisci cose nuove'''

'''Grafici a linea'''
#Matplotlib
#Pyplot
#Grafico a linea: 
# plt.plot
#plt.clf ( cancella il precedente)

'''Grafici a barre'''


'''Istogramma'''

'''Scatterplot'''
#Relazioni tra le variabili

'''Grafico a torta'''

'''Box plot'''

'''Heatmap'''



'''Seaborn:
S'integra molto bene con Pandas '''
#import  seaborn and pyplot
import seaborn as sns
from matplotlib import pyplot as plt

# Apply the default theme
sns.set_theme()

tips = sns.load_dataset
print(tips)

# Create a visualization
sns.relplot(
    data=tips,
    x="totali_bill", y="tip", col="time",
    hue="smoker", style="smoker", size="size",
)
plt.show()

'''Rappresentare distribuzioni'''
'''Rappresentazione dati categorici'''
sns.catplot 
'''Analisi multivariata'''


