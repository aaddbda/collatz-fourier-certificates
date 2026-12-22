import csv
from random import Random
S=2**40
def load(file):
 with open(file) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(file,rows):
 with open(file,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def savep(name,rows):save(name+'.tsv',rows)
