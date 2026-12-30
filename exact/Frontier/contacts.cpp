// A second traversal. Start with the number of lines of each source
// direction. Assemble ordered target columns independently, then join them.
#define COMPASS_EMBED_SUPPORTS
#if !defined(COMPASS_GEOMETRY) && !defined(COMPASS_SAVE_SIGNED)
#define COMPASS_GEOMETRY
#endif
#include "supports.cpp"
#ifdef COMPASS_LINEAR
static constexpr bool uniform=true;
#else
static constexpr bool uniform=false;
#endif

#include "members.hpp"
static_assert(budget>=8 && budget<=19);
struct RowOption {
    uint64_t key=0,reflected=0;
    unsigned __int128 heights=0;
    int k, contacts;
    size_t index=0;
    array<int,4> positions{};
    array<int,4> on{};
    int pure[2]={};
    int solo=0,partial=0;
};
#include "drift.hpp"
#include "contacts.hpp"
struct Running {
    Schedules::Live live;
    Running(){live.fill(~uint64_t(0));}
    int contacts=0;
    Members members=~Members(0);
    int used=0,solo=0,partial=0,fullTiles=0;
    int seen[2]={},pure[2]={},on[4]={};
};
#include "extreme.hpp"
#include "prefix.hpp"
#include "reduced.hpp"
struct Fast:Supports {
    Reduced small;
    bool compressed=false;
    // ExtraLines.md uses d=n physical directions and n=ns source lines.
    int margin()const {
        if(m==1)return 0;
        return kind==2?(n+1)/3:n/2;
    }
    Extreme extreme;
    Prefix prefix;
    Schedules plan;
    Drift drift;
    const CornerRules *rules=nullptr;
    vector<RowOption> opts[limit];
    List sequence{};
    // Reflection sends the ordered union of supports of I,H to the same
    // union in the reflected direction, exchanging labels. Remove the
    // slots without either placement before comparing.
    bool link(int t,RowOption &a)const {
        if(kind>=2) {
            int reversal=phi(dir[t],1),shift=0;
            for(int z=a.positions[0]|a.positions[1]; z; z&=z-1) {
                int bit=z&-z;
                unsigned x=!!(bit&a.positions[0]),y=!!(bit&a.positions[1]);
                a.key=(a.key<<2)|(x+2*y);
                unsigned u=y+2*x;
                if(reversal>0)a.reflected=(a.reflected<<2)|u;
                else a.reflected|=uint64_t(u)<<shift;
                shift+=2;
            }
            if(dst[1][dir[t]]==dir[t] && a.key!=a.reflected)return false;
        }
        // Each side has length one. Its multiset of positive source
        // lengths cannot strictly contain that of another side.
        static_assert(limit<=24);
        for(unsigned __int128 item:a.on)if(item) {
            while(item&a.heights)item<<=limit;
            a.heights|=item;
        }
        return true;
    }
    bool compatible(int d,int t,const RowOption &a)const {
        if(a.key) {
            int peer=dst[1][dir[t]];
            assert(v&bit(peer));
            int i=idx[peer];
            if(sequence[i]<d && a.reflected!=opts[i][choice[i]].key)return false;
        }
        if(a.heights)for(int j=0;j<d;j++) {
            int x=order[j];
            unsigned __int128 b0=opts[x][choice[x]].heights;
            if(!b0 || b0==a.heights)continue;
            if((a.heights&b0)==a.heights || (a.heights&b0)==b0)return false;
        }
        return true;
    }
    List order{},low{},high{},cost{};
    array<size_t,limit> choice{};
    bool known[limit]={};
    ll value[limit]={},den=0;
    ll column_options=0,joined=0;
    // Find every direction fixed by the signed-length equations. In
    // particular this forces a second support on many outside directions.
    bool directions(setbits used) {
        dcount=0;
        int mtx[limit][limit+1]={};
        for(int t=0;t<n;t++) {
            int y=dir[t];
            for(int i=0;i<4;i++) {
                int x=src[i][y];
                incoming[i][t]=used&bit(x)?idx[x]:-1;
            }
            if(!(used&bit(y)))continue;
            D[dcount]=t;
            for(int i=0;i<4;i++)mtx[idx[dst[i][y]]][dcount]+=phi(y,i);
            dcount++;
        }
        if(!rank2(used))return false;
        ll z[limit][limit+1]={},prev=1;
        for(int t=0;t<n;t++) {
            int count=0;
            for(int i=0;i<4;i++)count+=incoming[i][t]>=0;
            if(count<(dir[t]%m?2:1))return false;
            for(int j=0;j<dcount;j++)z[t][j]=mtx[t][j];
            z[t][dcount]=dir[t]%m==0;
            known[t]=false;
        }
        // Fraction-free Gauss-Jordan. The pivot rows end with a common
        // diagonal. Free columns still present in a row mean no fixed value.
        int rank=0;List pivot{};
        for(int j=0;j<dcount;j++) {
            int p=rank;
            while(p<n&&!z[p][j])p++;
            if(p==n)continue;
            if(p!=rank)swap(z[p],z[rank]);
            ll det=z[rank][j];
            for(int t=0;t<n;t++)if(t!=rank) {
                ll a=z[t][j];
                for(int i=0;i<=dcount;i++) {
                    __int128 num=__int128(z[t][i])*det-__int128(z[rank][i])*a;
                    assert(num%prev==0);
                    z[t][i]=num/prev;
                }
            }
            prev=det;pivot[rank++]=j;
        }
        for(int j=rank;j<n;j++)if(z[j][dcount])return false;
        den=abs(prev);
        for(int u=0;u<rank;u++) {
            int j=pivot[u],x=D[j];
            assert(z[u][j]==prev);
            known[x]=true;
            for(int i=0;i<dcount;i++)if(i!=j&&z[u][i])known[x]=false;
            if(known[x])value[x]=(prev>0?1:-1)*z[u][dcount];
        }
        return true;
    }
    void pattern(int t,int i,int seen,int pairs,RowOption a) {
        int k=a.k,all=(1<<k)-1,outer=dir[t]%m?0:1<<(k-1);
        if(m==1&&!(plan.prefix[t][k][i]>>a.contacts&1))return;
        if(i==4) {
            if(seen!=all||(pairs|outer)!=all||(a.pure[0]&a.pure[1]))return;
            int extlines=a.pure[0]|a.pure[1];
            if(__builtin_popcount(a.contacts)==1)a.solo=extlines;else a.partial=extlines;
            ll lengths[limit]={};bool free[limit]={};
            for(int j=0;j<4;j++) {
                int x=incoming[j][t];
                if(x<0)continue;
                for(int z=a.positions[j];z;z&=z-1) {
                    int at=__builtin_ctz(z);
                    if(na[x]!=1||!known[x])free[at]=true;
                    else lengths[at]+=phi(dir[x],j)*value[x];
                }
            }
            for(int j=0;j<k;j++)if(!free[j]&&lengths[j]!=((outer>>j&1)?den:0))return;
            if(a.contacts) {
                int j=(3*(dir[t]/m))%5;
                if(!(extreme.side[j][a.contacts]&extreme.base&drift.partial[drift.bits[j][a.contacts]]))return;
            }
            if(!link(t,a))return;
            opts[t].push_back(a);column_options++;
            return;
        }
        int x=incoming[i][t];
        if(x<0){pattern(t,i+1,seen,pairs,a);return;}
        int s=phi(dir[x],i);
        for(int z=all;z;z--) {
            if(__builtin_popcount(z)!=na[x])continue;
            RowOption b0=a;
            b0.positions[i]=z;
            if(z&outer) {
                if(na[x]==1 && known[x] && (s*value[x]<=0||s*value[x]>den))continue;
                int j=srcstart[x]+(s==1?na[x]-1:0);
                b0.contacts|=1<<i;
                b0.on[i]=1<<j;b0.pure[s>0]|=1<<j;
            }
            pattern(t,i+1,seen|z,pairs|(seen&z),b0);
        }
    }
    void materialize() {
        nt=0;ext.fill(0);
        for(int t=0;t<n;t++) {
            const auto& a=opts[t][choice[t]];
            np[t]=a.k;start[t]=nt;
            for(int j=0;j<a.k;j++)targetdir[nt+j]=dir[t];
            ext[nt+a.k-1]=a.contacts;
            for(int i=0;i<4;i++) {
                int x=incoming[i][t];
                if(x<0)continue;
                int s=phi(dir[x],i),j=srcstart[x]+(s==1?0:na[x]-1);
                for(int z=a.positions[i];z;z&=z-1) {
                    imageid[i][j]=nt+__builtin_ctz(z);face[i][j]=s;
                    j+=s;
                }
            }
            nt+=a.k;
        }
        assert(nt<=limit);
        finish();
    }
    void join(int d,Running r) {
        if(d==n) {if(r.members&drift.whole[r.contacts])materialize();return;}
        int t=order[d];
        for(size_t j=0;j<opts[t].size();j++) {
            const auto& a=opts[t][j];
            if(r.used+a.k+cost[d]>limit) break;
#ifdef COMPASS_GAP
            if(d+1==n && r.used+a.k<ns+margin())continue;
#endif
            if((a.pure[0]&r.pure[1])||(a.pure[1]&r.pure[0])||
               (a.solo&r.partial)||(a.partial&r.solo)||(a.solo&&(r.fullTiles&a.contacts)))continue;
            Running cur=r;cur.used+=a.k;
            if(m==1&&!plan.use(t,a.k,a.contacts,cur.live))continue;
            if(a.contacts) {
                int side=(3*(dir[t]/m))%5;
                cur.contacts|=drift.bits[side][a.contacts];
                cur.members&=extreme.side[side][a.contacts]&drift.partial[cur.contacts];
                if(!cur.members)continue;
                cur.members&=extreme.check(*this,a,r);
                if(!cur.members)continue;
            }
            cur.solo|=a.solo;cur.partial|=a.partial;
            if(a.solo)cur.fullTiles|=a.contacts;
            for(int i=0;i<4;i++)cur.on[i]|=a.on[i];
            for(int i=0;i<2;i++) {
                cur.pure[i]|=a.pure[i];
                int u=incoming[i][t];
                if(u>=0)cur.seen[i]|=((1<<na[u])-1)<<srcstart[u];
            }
            if((cur.on[0]^cur.on[1])&cur.seen[0]&cur.seen[1])continue;
            if(__builtin_popcount(cur.on[0]&cur.on[2])>1||
               __builtin_popcount(cur.on[0]&cur.on[3])>1||
               __builtin_popcount(cur.on[2]&cur.on[3])>1)continue;
            if(!compatible(d,t,a))continue;
            int& height=compressed?small.rank:prefix.rank;
            int before=height;
            bool ok=compressed?small.column(*this,a,cur):
                ((m!=1 && !uniform) || prefix.column(*this,t,a,cur));
            if(ok) {
                joined++;choice[t]=j;
                join(d+1,cur);
            }
            height=before;
        }
    }
    void columns() {
        int required=0;
        for(int t=0;t<n;t++) {
            int u=0,l=1,side=dir[t]%m==0;
            for(int i=0;i<4;i++) {
                int x=incoming[i][t];
                if(x<0)continue;
                l=max(l,na[x]);u+=na[x];
                if(side&&na[x]==1&&known[x]) {
                    ll a=phi(dir[x],i)*value[x];
                    if(a<=0||a>den)l=max(l,2);
                }
            }
            high[t]=(u+side)/2;
            if(l>high[t])return;
            low[t]=l;required+=l;
        }
        if(required>limit)return;
        if(m==1&&!plan.prepare(*this))return;
#ifdef CONTACT_SURVEY
        return;
#endif
        for(int t=0;t<n;t++) {
            order[t]=t;opts[t].clear();
            for(int k=low[t];k<=min(high[t],limit-required+low[t]);k++) {
                RowOption a{};a.k=k;
                pattern(t,0,0,0,a);
            }
            if(opts[t].empty())return;
        }
        mults++;
        sort(order.begin(),order.begin()+n,[&](int a,int t){return opts[a].size()<opts[t].size();});
        int total=0;
        for(int j=n-1;j>=0;j--) {
            sequence[order[j]]=j;
            cost[j]=total;total+=opts[order[j]].front().k;
        }
        if(total<=limit) {
#ifdef COMPASS_REDUCED
            compressed=small.init(*this);
            if(compressed)for(int t=0;t<n;t++)
                for(auto& a:opts[t])small.prepare(*this,t,a);
#endif
            if(!compressed && (m==1 || uniform) && !prefix.init(*this))return;
            join(0,Running{});
        }
    }
    void allocate(int d,int nlines) {
#ifdef COMPASS_GAP
        if(nlines+(dcount-d)>limit-margin())return;
#endif
        if(d==dcount){ns=nlines;columns();return;}
        int x=D[d],z=dir[x],possible=1+(limit-n)/weight(image[z]);
        possible=min(possible,limit-nlines-(dcount-d-1));
        srcstart[x]=nlines;
        for(int l=1;l<=possible;l++) {
            sourcedir[nlines+l-1]=z;na[x]=l;
            allocate(d+1,nlines+l);
        }
    }
    bool next() {
        int mm,f,w,x,y;
        int got=scanf("%d%d%d%d%d%d",&mm,&f,&w,&x,&y,&n);
        if(got==EOF && feof(stdin) && !ferror(stdin))return false;
        if(got!=6) {
            fprintf(stderr,"Invalid or incomplete direction header\n");
            exit(2);
        }
        assert(n>=5&&n<=limit&&mm>=1&&mm<=maxM);
        setup(mm,f,w,x,y);maps();
        rules=&CornerRules::forTurn(h/(2*m));drift.setup(*rules,m,g,sign);v=0;setbits all=0;
        for(int t=0;t<n;t++) {
            int z=0;
            if(scanf("%d",&z)!=1)exit(2);
            assert(z>=0&&z<q);
            dir[t]=z;v|=bit(z);idx[z]=t;
        }
        assert(!(sides&~v)&&weight(v)==n);
        for(int t=0;t<n;t++)if(!(image[dir[t]]&~v))all|=bit(dir[t]);
        phasecount++;
        extreme.setup(*this,*rules,drift.base);
        if(!extreme.base)return true;
        if(m==1) plan.setup(*this);
#ifdef CONTACT_SURVEY
        if(m!=1)return true;
#endif
        for(setbits used=all;used;used=(used-1)&all)if(directions(used)) {
            masks++;
            allocate(0,0);
        }
#ifdef CONTACT_SURVEY
        printf("%d %d %d %d %zu %d %d %d\n",kind,h,b,c,plan.plans.size(),plan.allocated,plan.kept,plan.hits);
#endif
        return true;
    }
};
int main() {
    Fast z;
    while(z.next()){}
    if(fflush(stdout) || ferror(stdout))return 2;
    fprintf(stderr,"records=%d masks=%lld multiplicities=%lld options=%lld joints=%lld assignments=%lld corners=%lld signed=%lld geometry=%lld\n",
            z.phasecount,z.masks,z.mults,z.column_options,z.joined,z.assignments,z.corners,z.balance,z.positions);
}
