"""Gun Wa: periodic Vigenere / Beaufort / Porta at periods 1-20 on the 81- and 77-letter variants,
against a null of random 81-letter strings (same letter frequencies) at each period."""
import subprocess,random,json
random.seed(10)
QG='data/quadgrams_en.f32'
def run(ct,mode,per,R=8,I=60000,seed=1):
    open('/tmp/gw.txt','w').write(ct)
    o=subprocess.run(['nice','-n19','/tmp/polysa',QG,'/tmp/gw.txt',str(mode),str(per),str(R),str(I),str(seed)],capture_output=True,text=True).stdout.split('\t')
    return float(o[1]),o[2],o[3].strip()
res={}
for var in ('ct81','ct77'):
    ct=open(f'data/gunwa/{var}.txt').read().strip()
    for mode,name in ((0,'vigenere'),(1,'beaufort'),(6,'porta')):
        for per in range(1,21):
            s,pt,key=run(ct,mode,per)
            nul=[run(''.join(random.sample(ct,len(ct))),mode,per,R=4,seed=99+i)[0] for i in range(3)]
            res[f'{var}/{name}/{per}']=dict(score=s,null=nul,pt=pt,key=key)
            flag=' <==' if s>max(nul)+0.15 else ''
            print(var,name,per,round(s,3),'null max',round(max(nul),3),pt[:50],key,flag,flush=True)
json.dump(res,open('results/gunwa_periodic.json','w'),indent=1)
