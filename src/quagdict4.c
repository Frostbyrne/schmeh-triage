// Keyword-Quagmire dictionary attack. For each keyword: keyed alphabet = keyword letters (deduped) + rest of A-Z.
// mode 2: Quagmire I (keyed PT alphabet, straight CT); 3: Quag II (straight PT, keyed CT); 4: Quag III (both keyed, same)
// For each keyword x mode x period in [p0,p1]: hill-climb the period shifts (restarts R, iters I). Report best per keyword.
// usage: quagdict quadgrams.f32 ct.txt words.txt p0 p1 R I seed out.tsv
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static float Q[26*26*26*26]; static unsigned long long rs;
static inline unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
int n, ct[400], pt[400];
static void keyed(const char*w,int*A){ int used[26]={0},m=0; for(const char*p=w;*p;p++){ int c=*p-'A'; if(c<0||c>25||used[c]) continue; used[c]=1; A[m++]=c; } for(int c=0;c<26;c++) if(!used[c]) A[m++]=c; }
static double scoreK(const int*PA,const int*CAinv,const int*k,int per){ double s=0; for(int i=0;i<n;i++){ int j=(CAinv[ct[i]]-k[i%per]+26)%26; pt[i]=PA[j]; }
  for(int i=0;i+3<n;i++) s+=Q[((pt[i]*26+pt[i+1])*26+pt[i+2])*26+pt[i+3]]; return s; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); if(fread(Q,4,26*26*26*26,f)!=26*26*26*26) return 1; fclose(f);
  f=fopen(argv[2],"r"); int ch; while((ch=fgetc(f))!=EOF) if(ch>='A'&&ch<='Z') ct[n++]=ch-'A'; fclose(f);
  int p0=atoi(argv[4]),p1=atoi(argv[5]),R=atoi(argv[6]),I=atoi(argv[7]); rs=strtoull(argv[8],0,10)*2654435761ULL+3;
  FILE*W=fopen(argv[3],"r"),*O=fopen(argv[9],"w"); char w[64];
  while(fscanf(W,"%63s",w)==1){
    int K[26],S[26],Kinv[26],Sinv[26],K2[26],K2inv[26]; char w1[64],w2[64]; sscanf(w,"%63[^+]+%63s",w1,w2); keyed(w1,K); keyed(w2,K2); for(int i=0;i<26;i++) K2inv[K2[i]]=i; for(int i=0;i<26;i++){S[i]=i;} for(int i=0;i<26;i++){Kinv[K[i]]=i;Sinv[i]=i;}
    for(int mode=5;mode<=5;mode++){ const int*PA=K; const int*CAinv=K2inv;
      for(int per=p0;per<=p1;per++){ double G=-1e300; int bk[64];
        for(int r=0;r<R;r++){ int k[64]; for(int i=0;i<per;i++) k[i]=rnd()%26; double s=scoreK(PA,CAinv,k,per);
          for(int it=0;it<I;it++){ int pos=rnd()%per,old=k[pos]; k[pos]=rnd()%26; double s2=scoreK(PA,CAinv,k,per); if(s2>=s) s=s2; else k[pos]=old; }
          // exhaustive per-position polish
          for(int pass=0;pass<2;pass++) for(int pos=0;pos<per;pos++){ int bo=k[pos]; double bs=s; for(int v=0;v<26;v++){ k[pos]=v; double s2=scoreK(PA,CAinv,k,per); if(s2>bs){bs=s2;bo=v;} } k[pos]=bo; s=bs; }
          if(s>G){G=s; memcpy(bk,k,sizeof(int)*per);} }
        scoreK(PA,CAinv,bk,per); fprintf(O,"%s\t%d\t%d\t%.5f\t",w,mode,per,G/(n-3)); for(int i=0;i<n;i++) fputc('A'+pt[i],O); fputc('\t',O); for(int i=0;i<per;i++) fputc('A'+bk[i],O); fputc('\n',O); } } }
  fclose(O); return 0; }
