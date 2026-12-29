// A singleton with phase +/- z^j is a translated copy of P or -P
// in the template frame.  Keep its possible extremal side directions.
struct Drift {
    Members partial[1024],whole[1024];
    int bits[5][16];
    Members base;
    void setup(const CornerRules& rules,int m,const int* g,const int* sign) {
        base=rules.all;
        for(auto& row:bits)for(int& b:row)b=0;
        for(int x=0;x<1024;x++)partial[x]=whole[x]=base;
        bool did=false;
        for(int i=2;i<4;i++)if(g[i]%m==0) {
            bool negative=g[i]%(2*m)!=0;
            int twist=(g[i]+(negative?5*m:0))/(2*m)%5;
            auto src=[&](int k) {return (5+sign[i]*(k-twist))%5;};
            if(!negative) {
                assert(!did);did=true;
                for(int j=0;j<5;j++)for(int e=0;e<16;e++) {
                    int p=(5+sign[1]*(j-g[1]/(2*m)))%5;
                    bits[j][e]=((e&1)?1<<j:0)|((e&2)?1<<p:0)
                              |((e>>i&1)?1<<(5+src(j)):0);
                }
                for(int x=0;x<1024;x++)partial[x]=whole[x]=0;
            }
            Members any=0;
            // Sign of n_j dot v, for n_j=-z^j.  The 20 samples cover
            // the ten boundary rays and the ten open sectors.
            for(int b=0;b<20;b++) {
                int pos=0,neg=0;
                for(int j=0;j<5;j++) {
                    int d=(20+b-4*j)%20;
                    if(d>5&&d<15)pos|=1<<j;
                    if(d<5||d>15)neg|=1<<j;
                }
                int zero=31^pos^neg;
                Members accept=rules.all;
                for(int j=0;j<5;j++) {
                    int x=src(j);
                    int u=1<<((j+2)%5)|1<<((j+3)%5);
                    int v=1<<((x+2)%5)|1<<((x+3)%5);
                    bool forbidI=negative ? !(neg>>j&1) : (u&pos)!=0;
                    bool forbidQ=negative ? !(neg>>x&1) : (v&neg)!=0;
                    for(int mask=1;mask<16;mask++)
                        if((forbidI&&(mask&1))||(forbidQ&&(mask>>i&1)))
                            accept&=~rules.at[j][mask];
                }
                any|=accept;
                if(negative||!accept)continue;
                for(int x=0;x<1024;x++) {
                    int u=x&31,v=x>>5;
                    if((u&pos)||(v&neg))continue;
                    partial[x]|=accept;
                    if(!((u^v)&zero))whole[x]|=accept;
                }
            }
            base&=any;
        }
    }
};
