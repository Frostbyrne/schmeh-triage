"""Chinese gold bars: are the letter counts too uniform for ANY per-letter cipher (incl. Vigenere, running key, OTP)?
Under any cipher whose ciphertext letters are i.i.d. (or close to) from a distribution p, the count vector is
multinomial; the most uniform such case is p = uniform. Statistic: chi-square of counts vs uniform.
P-value = P(chi2 <= observed) under multinomial(N, uniform) by exact Monte Carlo (10^6 draws) + chi2 lower tail."""
import random,collections,math,json
L=open('data/goldbars/lines.txt').read().split(); T=''.join(L); N=len(T)
c=collections.Counter(T); counts=[c[ch] for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']; m=N/26
chi=sum((x-m)**2/m for x in counts)
random.seed(0); M=1000000; k=0
for _ in range(M):
    cc=[0]*26
    for _ in range(N): cc[random.randrange(26)]+=1
    if sum((x-m)**2/m for x in cc)<=chi: k+=1
# chi-square(25) lower tail via series
def chi2_cdf(x,df):
    a=df/2; s=0; term=(x/2)**a*math.exp(-x/2)/math.gamma(a+1)
    for i in range(200): s+=term; term*= (x/2)/(a+1+i)
    return s
res=dict(N=N,counts=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',counts)),chi2=chi,monte_carlo_hits=k,monte_carlo_draws=M,chi2_lower_tail_p=chi2_cdf(chi,25),
         within_line_repeats=sum(len(l)-len(set(l)) for l in L))
print(json.dumps(res,indent=1)); json.dump(res,open('results/goldbars_uniformity.json','w'),indent=1)
