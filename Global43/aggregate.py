"""Independent collection from first-block correlations and second-block amplitudes."""
from pathlib import Path
from math import isqrt
import csv,struct,sys
from collections import defaultdict,Counter
if not __debug__:raise RuntimeError
def read(name):
 with open(name) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(name,rows):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
  w.writeheader();w.writerows(rows)
