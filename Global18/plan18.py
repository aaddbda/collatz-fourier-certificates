from angles import S
N=3**9;H=729;q=3**78;L=q*H;step=q//N
panels={name:(int(c),2**14) for name,j,c,trig in map(str.split,open('regular.tsv')) if '_' in name}
panels.update({str(n<<k):(n<<k,2**23) for n in (5,7,11,13) for k in range(1,5)})
assert len(panels)==len(set(c for c,T in panels.values()))==34
for name,(c,T) in panels.items():
 j=int(name[:2]) if '_' in name else 96
 assert 0<c<step and c%3**(96-j)==0 and c%3**(97-j)
if __name__=='__main__':
 for name,(c,T) in panels.items():print(name,T)
