"""Gun Wa as a 9x9 grid: undo route transpositions (rows/columns, reversals, boustrophedon, spirals, diagonals),
then apply periodic Vigenere/Beaufort (periods 1-12) and plaintext autokey (primer 1-9). Calibrated solvers from earlier.
A hit must clearly beat the null of shuffled-ciphertext runs and read as English."""
import subprocess,json,sys,random
sys.path.insert(0,'src'); import autokey as AK
c=open('data/gunwa/ct81.txt').read().strip(); N=9
def grid_routes():
    idx=[[r*N+k for k in range(N)] for r in range(N)]
    R={}
    R['rows']=[i for row in idx for i in row]
    R['rows_rev']=R['rows'][::-1]
    R['cols']=[idx[r][k] for k in range(N) for r in range(N)]
    R['cols_rtl']=[idx[r][k] for k in range(N-1,-1,-1) for r in range(N)]          # Chinese: columns right-to-left, top-down
    R['cols_rtl_up']=[idx[r][k] for k in range(N-1,-1,-1) for r in range(N-1,-1,-1)]
    R['cols_up']=[idx[r][k] for k in range(N) for r in range(N-1,-1,-1)]
    R['boustro_rows']=[i for r,row in enumerate(idx) for i in (row if r%2==0 else row[::-1])]
    R['boustro_cols']=[idx[r][k] for k in range(N) for r in (range(N) if k%2==0 else range(N-1,-1,-1))]
    R['boustro_cols_rtl']=[idx[r][k] for j,k in enumerate(range(N-1,-1,-1)) for r in (range(N) if j%2==0 else range(N-1,-1,-1))]
    sp=[];t,b,l,r=0,N-1,0,N-1
    while t<=b and l<=r:
        sp+=[idx[t][k] for k in range(l,r+1)]; t+=1
        sp+=[idx[k][r] for k in range(t,b+1)]; r-=1
        if t<=b: sp+=[idx[b][k] for k in range(r,l-1,-1)]; b-=1
        if l<=r: sp+=[idx[k][l] for k in range(b,t-1,-1)]; l+=1
    R['spiral_in']=sp; R['spiral_out']=sp[::-1]
    R['diag']=[idx[r][s-r] for s in range(2*N-1) for r in range(N) if 0<=s-r<N]
    R['antidiag']=[idx[r][N-1-(s-r)] for s in range(2*N-1) for r in range(N) if 0<=s-r<N]
    return R
def run(ct,mode,per,R=6,I=40000,seed=1):
    open('/tmp/gr.txt','w').write(ct)
    o=subprocess.run(['nice','-n19','/tmp/polysa','data/quadgrams_en.f32','/tmp/gr.txt',str(mode),str(per),str(R),str(I),str(seed)],capture_output=True,text=True).stdout.split('\t')
    return float(o[1]),o[2]
res={}
for name,route in grid_routes().items():
    assert sorted(route)==list(range(81))
    for direction in ('read','write'):
        # 'read': ciphertext was written along rows, plaintext is read along route -> pt order = c[route]
        # 'write': plaintext written along route, ciphertext read along rows -> invert
        if direction=='read': t=''.join(c[i] for i in route)
        else:
            t=['']*81
            for j,i in enumerate(route): t[i]=c[j]
            t=''.join(t)
        best=(-9,'','')
        for mode in (0,1):
            for per in range(1,13):
                s,pt=run(t,mode,per)
                if s>best[0]: best=(s,pt,f'{"vig" if mode==0 else "beau"}{per}')
        ak=max((AK.solve([ord(x)-65 for x in t],L,'pt',False,R=6,I=1500)+(L,) for L in range(1,10)),key=lambda x:x[0])
        res[f'{name}/{direction}']=dict(best_periodic=best,best_autokey=dict(score=ak[0],pt=ak[1],L=ak[3]))
        print(name,direction,round(best[0],3),best[2],best[1][:40],'| autokey',round(ak[0],3),ak[1][:30],flush=True)
json.dump(res,open('results/gunwa_routes.json','w'),indent=1)
