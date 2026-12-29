// Vertex pullbacks and endpoint tests on shared exterior lines.
struct Extreme {
    Members base;
    Members side[5][16];
    Members both[4][4][limit];
    struct Mark { int i,j,x; };
    bool sectors(Members id,const CornerRules& rule,const int* g,const int* s) {
        Mark p[6]; int n=0;
        for(int j=0;j<5;j++)for(int a=1;a<16;a++)if(id&rule.at[j][a])
            for(int i:{0,2,3})if(a>>i&1) {
                assert(n<6);
                p[n++]={i,j,(10+s[i]*(2*j-g[i]))%10};
            }
        int group[6]={},common[4][4]={};
        for(int i=0;i<n;i++)group[i]=1<<i;
        for(int i=0;i<n;i++)for(int j=0;j<i;j++) {
            int w=abs(p[i].x-p[j].x);w=min(w,10-w);
            if(!w)return false; // same center and shared marked point
            if(w>1)continue;
            if(++common[min(p[i].i,p[j].i)][max(p[i].i,p[j].i)]>1)return false;
            int bits=group[i]|group[j];
            for(int t=0;t<n;t++)if(bits>>t&1)group[t]=bits;
        }
        int cover[5][6]={};
        for(int j=0;j<n;j++) {
            auto [i,v,x]=p[j];
            bool live=false;
            for(int k=0;k<6;k++) {
                int t=2*k-5;
                bool ok=true;
                for(int l=0;l<n;l++)if(group[j]>>l&1) {
                    int diff=(4*(x-p[l].x)+s[i]*t+100)%40-20;
                    if(abs(diff)>=6)ok=false;
                }
                if(!ok)continue;
                live=true;
                cover[v][k]|=1<<i;
                if(!i)cover[(5+s[1]*v+g[1]/2)%5][s[1]>0?k:5-k]|=2;
            }
            if(!live)return false;
        }
        for(auto& row:cover)for(int mask:row)if(!mask)return false;
        for(int j=0;j<5;j++)for(int a=1;a<16;a++)
            if(!(a&cover[(j+2)%5][0])||!(a&cover[(j+3)%5][5]))side[j][a]&=~id;
        return true;
    }
    template<class State>
    void setup(const State& st,const CornerRules& rules,Members initial) {
        base=initial;
        for(int j=0;j<5;j++)for(int a=0;a<16;a++)side[j][a]=rules.side[j][a];
        if(st.m==1)for(int t=0;t<rules.count;t++) {
            Members id=Members(1)<<t;
            if((id&base)&&!sectors(id,rules,st.g,st.sign))base&=~id;
        }
        for(int t=0;t<st.n;t++) {
            Members end[4][2]={};int x=st.dir[t];
            for(int i=0;i<4;i++) {
                int y=st.dst[i][x];
                if(y%st.m)continue;
                int j=(3*(y/st.m))%5;
                for(int u=0;u<2;u++) {
                    int p=(j+2+(u^(st.sign[i]<0)))%5;
                    for(int mask=1;mask<16;mask++)if(mask>>i&1)
                        end[i][u]|=rules.at[p][mask];
                }
            }
            for(int i=0;i<4;i++)for(int j=0;j<4;j++) {
                Members bad=(end[i][0]&end[i][1])|(end[j][0]&end[j][1])
                           |(end[i][0]&end[j][0])|(end[i][1]&end[j][1]);
                both[i][j][t]=base&~bad;
            }
        }
    }
    template<class State>
    Members check(const State& st,const RowOption& a,const Running& r)const {
        Members result=base;
        for(int i=0;i<4;i++)if(a.on[i])for(int j=0;j<4;j++)
            if(i!=j&&(i>=2||j>=2)&&(a.on[i]&(a.on[j]|r.on[j]))) {
                int u=__builtin_ctz(unsigned(a.on[i]));
                result&=both[i][j][st.idx[st.sourcedir[u]]];
            }
        return result;
    }
};
