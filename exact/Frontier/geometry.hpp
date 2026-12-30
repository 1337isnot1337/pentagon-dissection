// Offset equations. Unknowns are apothem h and -b/2,-conj(b)/2,-c/2,-conj(c)/2.
// A term (i,k,t) means t * zeta^k times the i-th unknown.
namespace compass {
constexpr int width=10*maxM;
struct Term {int i,k,t;};
struct Form:vector<Term> {
    void add(const Form &f,int sign=1) {
        for(auto a:f)push_back({a.i,a.k,sign*a.t});
    }
    void add(int v,int k=0,int t=1){push_back({v,k,t});}
    void scale(int t) {for(auto &u:*this)u.t*=t;}
    void compact() {
        int j=0;
        for(auto a:*this) {
            int u=0;
            while(u<j&&((*this)[u].i!=a.i||(*this)[u].k!=a.k))u++;
            if(u<j)(*this)[u].t+=a.t;
            else (*this)[j++]=a;
        }
        resize(j);
        erase(remove_if(begin(),end(),[](Term a){return a.t==0;}),end());
    }
};
using Row=array<int,5>;
struct Field {
    int N,p;
    int power[width],trace[width];
    int mul(int a,int b)const{return int(ll(a)*b%p);}
    int pow(int a,int k)const {
        int y=1;
        for(;k;k/=2,a=mul(a,a))if(k&1)y=mul(y,a);
        return y;
    }
    void init(int n) {
        if(N==n)return;
        N=n;
        for(p=1000000/N*N+1;;p+=N) {
            int i=2;while(i*i<=p&&p%i)i++;
            if(i*i>p)break;
        }
        for(int a=2;;a++) {
            int z=pow(a,(p-1)/N);
            bool ok=pow(z,N)==1;
            for(int j=1;j<N&&ok;j++)if(N%j==0&&pow(z,j)==1)ok=false;
            if(ok){for(int j=0;j<N;j++)power[j]=pow(z,j);break;}
        }
        // The sum over all d-th roots of their k-th powers is d if d|k
        // and zero otherwise. Remove all roots of smaller orders.
        for(int k=0;k<N;k++) {
            int a[width+1]={};
            for(int d=1;d<=N;d++)if(N%d==0) {
                a[d]=k%d?0:d;
                for(int j=1;j<d;j++)if(d%j==0)a[d]-=a[j];
            }
            trace[k]=a[N];
        }
    }
    Row eval(const Form& f)const {
        Row a{};
        for(auto t:f) {
            assert(t.k>=0&&t.k<N);
            a[t.i]=(a[t.i]+mul(t.t,power[t.k])+p)%p;
        }
        return a;
    }
    // Expand a determinant exactly, modulo X^N-1. Signed 64-bit arithmetic
    // suffices: each entry has coefficient norm ≤172, size ≤5.
    bool zero(const Form *const *rows,int take)const {
        ll polys[32][width];
        for(int j=take;;j=(j-1)&take) {
            fill_n(polys[j],N,0LL);
            if(j==0)break;
        }
        polys[0][0]=1;
        for(int mask=0;mask<take;mask++)if(!(mask&~take)) {
            int d=__builtin_popcount(mask);
            for(auto a:*rows[d])if(take>>a.i&1 && !(mask>>a.i&1)) {
                int s=(__builtin_parity(mask>>(a.i+1))?-1:1)*a.t;
                ll *out=polys[mask|(1<<a.i)];
                for(int i=0;i<N;i++)out[i+a.k<N?i+a.k:i+a.k-N]+=s*polys[mask][i];
            }
        }
        ll *f=polys[take];
        bool allzero=true;
        for(int i=0;i<N;i++)allzero=allzero&&f[i]==0;
        if(allzero)return true;
        // Tr(zeta^{-k} f) for all k. These vanish exactly when f is zero,
        // by invertibility of the N-point discrete Fourier transform.
        for(int k=0;k<N;k++) {
            ll v=0;
            for(int j=0;j<N;j++)v+=f[j]*trace[j>=k?j-k:N+j-k];
            if(v!=0)return false;
        }
        return true;
    }
};
struct Rank {
    const Field &field;
    int rank=0,mask=0,piv[5]={};
    Row basis[5]{};
    Form original[5];
    explicit Rank(const Field &a):field(a){}
    bool insert(const Form& f,bool check=false) {
        Row v=field.eval(f);
        for(int i=0;i<rank;i++) {
            int t=v[piv[i]];
            for(int j=0;j<5;j++)v[j]=(v[j]+field.p-field.mul(t,basis[i][j]))%field.p;
        }
        int j=0;while(j<5&&!v[j])j++;
        if(j==5)return false;
        if(check)return true;
        int inv=field.pow(v[j],field.p-2);
        for(int k=0;k<5;k++)basis[rank][k]=field.mul(v[k],inv);
        original[rank]=f;piv[rank++]=j;mask|=1<<j;
        return true;
    }
    // A nonzero minor mod p proves a nonzero minor over Q(zeta). Verify
    // the additional minors exactly before claiming a forbidden equality.
    bool forced(Form f) {
        f.compact();
        if(f.empty())return true;
        if(insert(f,true))return false;
        const Form *rows[5];
        for(int i=0;i<rank;i++)rows[i]=&original[i];
        rows[rank]=&f;
        for(int j=0;j<5;j++)if(!(mask>>j&1))
            if(!field.zero(rows,mask|(1<<j)))return false;
        return true;
    }
};
struct Arc {int x,y,s;Form t;};
}
bool Supports::geometry() {
    using namespace compass;
    static Field field{};
    field.init(N);
    Rank rank(field);
    vector<Arc> arcs;arcs.reserve(3*ns);
    for(int j=0;j<ns;j++)for(int i=1;i<4;i++) {
        int x=imageid[0][j],y=imageid[i][j],d=targetdir[y];
        Form t;
        if(i>=2) {
            t.add(2*i-3,mod(-d),axisSign(d));
            t.add(2*i-2,d,axisSign(d));
        }
        arcs.push_back({x,y,face[i][j],t});
    }
    Form L[limit];
    int root[limit],freevar[limit]={};
    fill_n(root,nt,-1);
    // In each component write every offset as a signed root offset plus
    // a known linear form. An exterior line or an odd cycle fixes the root.
    for(int pass=0;pass<2;pass++)for(int a=0;a<nt;a++) {
        if(root[a]!=-1||(!pass&&!ext[a]))continue;
        root[a]=a;
        if(ext[a])L[a].add(0);else freevar[a]=1;
        bool change=true;
        while(change) {
            change=false;
            for(const Arc &e:arcs) {
                int x=e.x,y=e.y,t=1;
                if(root[x]==-1){swap(x,y);t=-e.s;}
                if(root[x]!=a||root[y]!=-1)continue;
                root[y]=a;
                L[y].add(L[x],e.s);L[y].add(e.t,t);
                freevar[y]=freevar[x]*e.s;
                change=true;
            }
        }
        Form fix;
        bool fixed=!freevar[a];
        if(!fixed)for(const Arc &e:arcs)if(root[e.x]==a) {
            int z=freevar[e.y]-e.s*freevar[e.x];
            if(!z)continue;
            assert(abs(z)==2);
            fix.add(L[e.x],z/2*e.s);fix.add(e.t,z/2);fix.add(L[e.y],-z/2);
            fixed=true;break;
        }
        for(int j=0;j<nt;j++)if(root[j]==a) {
            L[j].scale(2);
            if(fixed){L[j].add(fix,freevar[j]);freevar[j]=0;}
            L[j].compact();
            if(ext[j]) {
                auto eq=L[j];eq.add(0,0,-2);eq.compact();
                if(!eq.empty())rank.insert(eq);
                if(rank.rank==5)return false;
            }
        }
    }
    for(const auto &e:arcs) {
        Form eq=L[e.y];eq.add(L[e.x],-e.s);eq.add(e.t,-2);eq.compact();
        if(!eq.empty())rank.insert(eq);
        if(rank.rank==5)return false;
    }
    Form hreq;hreq.add(0);
    if(rank.forced(hreq))return false;
    for(int i=2;i<4;i++)if(g[i]%(2*m)==0) {
        Form t;t.add(2*i-3);
        if(rank.forced(t))return false;
    }
    int parity=sign[2]*sign[3], angle=mod(g[3]-parity*g[2]);
    if(angle%(2*m)==0) {
        Form t;t.add(3);t.add(parity==1?1:2,angle,-1);
        if(rank.forced(t))return false;
    }
    for(int j=0;j<nt;j++)for(int i=0;i<j;i++)if(targetdir[i]==targetdir[j]) {
        if(freevar[i]!=freevar[j]||(freevar[i]!=0&&root[i]!=root[j]))continue;
        Form t=L[i];t.add(L[j],-1);
        if(rank.forced(t))return false;
    }
    return true;
}
