// When the direction totals are fixed quarter-integers, eliminate one
// length per direction before the search. Keep the same strict interval
// tests as the full Bareiss code. Unknowns are four times signed lengths.
struct Reduced {
    static constexpr int cap=11;
    using Row=array<ll,cap+1>;
    using Short=array<short,cap+1>;
    vector<Short> rows;
    Row basis[cap];
    int n=0,rank=0,pivot[cap]={},original[cap],start[limit],end[limit],total[limit];
    ll answer[cap],den;
    unsigned bad[2],whole;
    template<class State>
    bool init(const State& st) {
        n=st.ns-st.dcount;rank=0;
        if(n<0||n>cap||st.m<2)return false;
        int at=0;
        for(int j=0;j<st.dcount;j++) {
            int x=st.D[j];
            if(!st.known[x])return false;
            ll a=4*st.value[x];
            if(a%st.den!=0||abs(a)>8*st.na[x]*st.den)return false;
            total[x]=a/st.den;
            start[x]=at;
            for(int k=1;k<st.na[x];k++)original[at++]=st.srcstart[x]+k;
            end[x]=at;
        }
        assert(at==n);
        rows.clear();
        if(!n)solve(st);
        return true;
    }
    template<class State>
    void prepare(const State& st,int t,RowOption& a) {
        a.index=rows.size();
        if(a.k==1)return;
        rows.resize(rows.size()+a.k-1);
        // Slot 0 is implied by the direction sum. The exterior, if
        // present, occupies the last slot of this ordered column.
        rows.back()[n]=a.contacts?4:0;
        for(int i=0;i<4;i++) {
            int x=st.incoming[i][t];
            if(x<0)continue;
            int s=st.phi(st.dir[x],i);
            int j=s==1?0:st.na[x]-1;
            for(unsigned z=a.positions[i];z;z&=z-1,j+=s) {
                int k=__builtin_ctz(z);
                if(!k)continue;
                Short& v=rows[a.index+k-1];
                if(j)v[start[x]+j-1]+=s;
                else {
                    for(int u=start[x];u<end[x];u++)v[u]-=s;
                    v[n]-=s*total[x];
                }
            }
        }
    }
    bool possible(const Row& v,const Running& r)const {
        ll low=0,high=0;
        bool open=false;
        unsigned known=r.pure[0]|r.pure[1];
        for(int k=0;k<n;k++)if(v[k]) {
            ll a=v[k];
            unsigned flag=1u<<original[k];
            if(known&flag) {
                if(r.pure[0]&flag)a=-a;
                if(r.solo&flag){low+=4*a;high+=4*a;}
                else {open=true;if(a>0)high+=4*a;else low+=4*a;}
            } else {open=true;low-=8*abs(a);high+=8*abs(a);}
        }
        return v[n]>=low+open&&v[n]<=high-open;
    }
    bool push(const Short& u,const Running& r) {
        Row v{};
        for(int i=0;i<=n;i++)v[i]=u[i];
        ll prev=1;
        for(int j=0;j<rank;j++) {
            const Row& a=basis[j];
            ll d=a[pivot[j]],b=v[pivot[j]];
            if(b||d!=prev)for(int k=0;k<=n;k++) {
                if(!v[k]&&(!b||!a[k]))continue;
                // Column norms are bounded by 8, or 788 for the demand.
                // The first nine cross products fit in a signed long long.
                if(j<9) {
                    ll z=d*v[k]-b*a[k];
                    assert(z%prev==0);v[k]=z/prev;
                } else {
                    __int128 z=__int128(d)*v[k]-__int128(b)*a[k];
                    assert(z%prev==0);v[k]=ll(z/prev);
                }
            }
            prev=d;
        }
        int j=0;
        while(j<n&&!v[j])++j;
        if(j==n)return !v[n];
        if(!possible(v,r))return false;
        pivot[rank]=j;basis[rank++]=v;
        return true;
    }
    template<class State>
    void solve(const State& st) {
        den=n?abs(basis[n-1][pivot[n-1]]):1;
        for(int j=n-1;j>=0;j--) {
            const Row& v=basis[j];
            __int128 t=__int128(den)*v[n];
            for(int i=j+1;i<n;i++)t-=__int128(v[pivot[i]])*answer[pivot[i]];
            assert(t%v[pivot[j]]==0);
            answer[pivot[j]]=ll(t/v[pivot[j]]);
        }
        bad[0]=bad[1]=whole=0;
        auto mark=[&](int id,ll a) {
            unsigned bit=1u<<id;
            if(abs(a)>=8*den){bad[0]=bad[1]=~0u;return;}
            if(a>=0||a< -4*den)bad[0]|=bit;
            if(a<=0||a>4*den)bad[1]|=bit;
            if(abs(a)==4*den)whole|=bit;
        };
        for(int j=0;j<st.dcount;j++) {
            int x=st.D[j];
            ll remain=total[x]*den;
            for(int u=start[x];u<end[x];u++) {
                remain-=answer[u];mark(original[u],answer[u]);
            }
            mark(st.srcstart[x],remain);
        }
    }
    bool check(const Running& r)const {
        return bad[0]!=~0u&&!(bad[0]&r.pure[0])&&!(bad[1]&r.pure[1])&&
               !(whole&r.partial)&&!(r.solo&~whole);
    }
    template<class State>
    bool column(const State& st,const RowOption& a,const Running& r) {
        // No pivot changes while rank stays full. If backtracking removes
        // a pivot, solve() refreshes the cache at the next full rank.
        if(rank==n&&!check(r))return false;
        for(int k=a.k-2;k>=0;k--) {
            const Short& v=rows[a.index+k];
            if(rank==n) {
                ll z=den*v[n];
                for(int j=0;j<n;j++)z-=v[j]*answer[j];
                if(z)return false;
            } else {
                if(!push(v,r))return false;
                if(rank==n){solve(st);if(!check(r))return false;}
            }
        }
        return true;
    }
};
