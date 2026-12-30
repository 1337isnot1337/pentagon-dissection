// At every m take v_j to be twice the signed length on source line j.
// Add the direction totals before selecting individual line slots.
// Use an append-only Bareiss basis so abandoning a branch only resets rank.
struct Prefix {
    using Row=array<ll,limit+1>;
    Row basis[limit];
    int n=0,rank=0,pivot[limit]={};
    static bool possible(const Row& v,int n,const Running& r) {
        ll lo=0,hi=0;
        bool lo_open=false,hi_open=false;
        for(int i=0;i<n;i++)if(v[i]) {
            // A chord is shorter than twice a side. At any exterior
            // occurrence, the signed length has known sign and is at most
            // one side, with equality exactly for a sole contributor.
            int bit=1<<i;
            ll a=v[i];
            if((r.pure[0]|r.pure[1])&bit) {
                if(r.pure[0]&bit)a=-a;
                if(r.solo&bit){lo+=2*a;hi+=2*a;}
                else {
                    assert(r.partial&bit);
                    if(a<0)lo+=2*a;
                    else hi+=2*a;
                    lo_open=hi_open=true;
                }
            } else {
                lo-=4*abs(a);hi+=4*abs(a);lo_open=hi_open=true;
            }
        }
        return (v[n]>lo || (v[n]==lo&&!lo_open))
            && (v[n]<hi || (v[n]==hi&&!hi_open));
    }
    bool add(Row v,const Running& r) {
        ll prev=1;
        for(int j=0;j<rank;j++) {
            const Row& a=basis[j];
            ll d=a[pivot[j]], b=v[pivot[j]];
            if(!b&&d==prev)continue;
            for(int i=0;i<=n;i++) {
                __int128 z=__int128(d)*v[i]-__int128(b)*a[i];
                assert(z%prev==0);
                v[i]=ll(z/prev);
            }
            prev=d;
        }
        int t=0;
        while(t<n&&!v[t])++t;
        if(t==n)return v[n]==0;
#ifndef COMPASS_EQUALITIES_ONLY
        if(!possible(v,n,r))return false;
#endif
        assert(rank<n);
        pivot[rank]=t;
        basis[rank++]=v;
        return true;
    }
    template<class State> bool init(const State& st) {
        n=st.ns; rank=0;
        Running r;
        if(st.m==1) {
            assert(st.n==5&&st.dcount==5);
            for(int x=0;x<5;x++) {
                Row v{};
                for(int k=0;k<st.na[x];k++)v[st.srcstart[x]+k]=1;
                v[n]=1;
                if(!add(v,r))return false;
            }
            return true;
        }
        for(int t=0;t<st.n;t++) {
            Row v{};
            for(int i=0;i<4;i++) {
                int x=st.incoming[i][t];
                if(x<0) continue;
                int sign=st.phi(st.dir[x],i);
                for(int j=0;j<st.na[x];j++)
                    v[st.srcstart[x]+j]+=sign;
            }
            v[n]=(st.dir[t]%st.m==0)?2:0;
            if(!add(v,r))return false;
        }
        return true;
    }
    template<class State>
    bool column(const State& st,int t,const RowOption& a,const Running& r) {
        // The last untested slot is redundant after the direction total.
        if(a.k==1)return true;
        Row rows[limit]={};
        for(int i=0;i<4;i++) {
            int x=st.incoming[i][t];
            if(x<0)continue;
            int s=st.phi(st.dir[x],i);
            int j=st.srcstart[x]+(s==1?0:st.na[x]-1);
            for(int z=a.positions[i];z;z&=z-1,j+=s) {
                assert(0<=j&&j<n);
                rows[__builtin_ctz(z)][j]+=s;
            }
        }
        rows[a.k-1][n]=a.contacts?2:0;
        for(int j=a.k-1;j>=1;j--)if(!add(rows[j],r))return false;
        return true;
    }
};
