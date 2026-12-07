"""Autokey (plaintext-keyed and ciphertext-keyed; Vigenere and Beaufort variants), primer lengths 1-15,
hill-climbing on primer with quadgram score. Calibrated on encrypted held-out English (81 letters)."""
import array,math,random,re,sys,json
Q=array.array('f'); Q.frombytes(open('data/quadgrams_en.f32','rb').read())
def sc(p): return sum(Q[((p[i]*26+p[i+1])*26+p[i+2])*26+p[i+3]] for i in range(len(p)-3))
def dec(c,pr,kind,beau):
    p=[]; L=len(pr)
    for i,x in enumerate(c):
        k=pr[i] if i<L else (p[i-L] if kind=='pt' else c[i-L])
        p.append(((k-x) if beau else (x-k))%26)
    return p
def solve(c,L,kind,beau,R=12,I=2500,seed=0):
    rnd=random.Random(seed); best=(-1e9,None)
    for r in range(R):
        pr=[rnd.randrange(26) for _ in range(L)]; s=sc(dec(c,pr,kind,beau))
        for it in range(I):
            q=pr[:]; q[rnd.randrange(L)]=rnd.randrange(26); s2=sc(dec(c,q,kind,beau))
            if s2>=s: pr,s=q,s2
        if s>best[0]: best=(s,pr)
    return best[0]/(len(c)-3),''.join(chr(65+v) for v in dec(c,best[1],kind,beau)),''.join(chr(65+v) for v in best[1])
if __name__=='__main__':
    H=re.sub('[^A-Z]','',open('data/heldout/pg1232.txt',errors='ignore').read().upper()); rnd=random.Random(3)
    # calibration
    for kind in ('pt','ct'):
        for L in (4,9):
            ok=0
            for t in range(3):
                j=rnd.randrange(len(H)-81); p=[ord(x)-65 for x in H[j:j+81]]; pr=[rnd.randrange(26) for _ in range(L)]
                c=[]; 
                for i,x in enumerate(p):
                    k=pr[i] if i<L else (p[i-L] if kind=='pt' else c[i-L]); c.append((x+k)%26)
                s,rec,_=solve(c,L,kind,False,seed=t); ok+=sum(a==chr(65+b) for a,b in zip(rec,p))/81>0.8
            print('calibration autokey',kind,'L',L,'recovered',ok,'/3',flush=True)
    res={}
    for var in ('ct81','ct77'):
        c=[ord(x)-65 for x in open(f'data/gunwa/{var}.txt').read().strip()]
        for kind in ('pt','ct'):
            for beau in (False,True):
                for L in range(1,16):
                    s,pt,pr=solve(c,L,kind,beau)
                    res[f'{var}/{kind}/{"beau" if beau else "vig"}/{L}']=dict(score=s,pt=pt,primer=pr)
        top=sorted(res.items(),key=lambda x:-x[1]['score'])[:5]
        print(var,'top autokey results:',[(k,round(v['score'],3),v['pt'][:40]) for k,v in top if k.startswith(var)])
    json.dump(res,open('results/gunwa_autokey.json','w'),indent=1)
