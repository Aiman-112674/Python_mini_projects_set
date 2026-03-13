import csv

def read_recipes_from_csv(recipes.csv.txt):
    recipess = []
    with open(recipes.csv.txt, mode= 'r') as file :
        reader = csv.DictReader(file)
        for  row in reader:
            
