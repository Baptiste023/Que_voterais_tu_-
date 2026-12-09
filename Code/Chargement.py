import pandas as pd

chemin_scrutin=R"C:\Users\bapti\Code en python\Que voterais tu\Donnees\scrutins_an.csv"
chemin_depute=R"C:\Users\bapti\Code en python\Que voterais tu\Donnees\deputes.csv"
chemin_votes=R"C:\Users\bapti\Code en python\Que voterais tu\Donnees\votes_an.csv.gz.tmp"


scrutin=pd.read_csv(chemin_scrutin)
#print(scrutin.shape)
#print(scrutin.head())
#print(scrutin.dtypes)
#print(scrutin.isna().sum())

deputes=pd.read_csv(chemin_depute)
#print(deputes.shape)
#print(deputes.head())
#print(deputes.dtypes)
#print(deputes.isna().sum())

votes = pd.read_csv(chemin_votes)
print(votes.shape)
print(votes.head())
print(votes.dtypes)
print(votes.isna().sum())

