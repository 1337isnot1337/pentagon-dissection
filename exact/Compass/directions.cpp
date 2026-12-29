// Six interior straight seams. All indices represent outward normals -zeta^i.
// Output: m family H B C number_of_unoriented_directions directions...
// Family 0 R/+++-; 1 R/++--; 2 S/+-++; 3 S/+-+-.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <unordered_set>
using namespace std;
using setbits=unsigned __int128;
using ll=long long;
#ifndef COMPASS_BUDGET
#define COMPASS_BUDGET 6
#endif
static constexpr int budget=COMPASS_BUDGET, limit=5+budget, maxM=4*(budget+2)*(budget+2)/15;
static_assert(maxM*5<128);
int weight(setbits b) {return __builtin_popcountll(uint64_t(b))+__builtin_popcountll(uint64_t(b>>64));}
int firstbit(setbits b) {
    assert(b);
    return uint64_t(b) ? __builtin_ctzll(uint64_t(b)) : 64+__builtin_ctzll(uint64_t(b>>64));
}
setbits bit(int i){return setbits(1)<<i;}
struct Hash {
    size_t operator()(setbits b) const {
        uint64_t c=uint64_t(b)*0x9E3779B97F4A7C15ull+uint64_t(b>>64);
        return c^(c>>29);
    }
};
struct Vec { int x=0,y=0; };
struct Phase {
    int m,N,q,kind,h,b,c;
    int g[4],sign[4],dst[4][maxM*5],sg[4][maxM*5],src[4][maxM*5];
    setbits image[maxM*5],sides;
    int mod(int k) const {return (k%N+N)%N;}
    void setup(int mm,int type,int ph,int pb,int pc) {
        m=mm;N=10*m;q=N/2;kind=type;h=ph;b=pb;c=pc;
        g[0]=0;g[1]=h;g[2]=b;g[3]=c;
        sign[0]=1;sign[1]=type<2?1:-1;
        sign[2]=type==1?-1:1;sign[3]=type==2?1:-1;
    }
    bool canonical() const {
        const bool mirror=kind>=2;
        if(gcd(m,gcd(b,c))!=1) return false;
        if(!mirror && c>=2*m) return false; // conjugation by a pentagon turn
        if(mirror && b>c) return false; // symmetry of the last two, or swap T,ST
        // For type 3, changing T to ST and exchanging remaining labels interchanges b,c.
        for(int u=1;u<N;u++) if(gcd(u,N)==1 && (u%5==1||(mirror && u%5==4))) {
            int x=mod(b*u),y=mod(c*u);
            if(!mirror) {
                if(kind==1) x=mod(x-y+y%(2*m));
                y%=2*m;
            }
            if(mirror && x>y) swap(x,y);
            if(x<b||(x==b && y<c)) return false;
            if(kind==1) {
                int v=mod(c*u-b*u+mod(b*u)%(2*m)),w=mod(b*u)%(2*m);
                if(v<b||(v==b && w<c)) return false;
            }
        }
        return true;
    }
    bool admissible() const {
        if(h%(2*m)==0 && b%(2*m)==0 && c%(2*m)==0) return false; // Dihedral
        int d[3]={},e[2]={},nd=0,ne=0;
        for(int i=0;i<4;i++) if(sign[i]>0)d[nd++]=g[i];else e[ne++]=g[i];
        if(nd==3) {
            bool even=false;
            for(int i=1;i<3;i++)for(int j=0;j<i;j++) {
                int u=mod(d[i]-d[j]);
                if(u==q) return false; // Opposite
                if(N/gcd(N,u)%2==0) even=true;
            }
            if(!even) return false; // Reflections
            for(int k=5;k<N;k+=10)for(int i=1;i<3;i++)for(int j=0;j<i;j++) {
                if(mod(k*(d[i]-d[j]))==q && mod(k*(d[3-i-j]+e[0]))!=0) return false;
            }
        } else {
            int a=d[1],t=e[0],u=e[1];
            if(mod(a+t-u)==0||mod(a+u-t)==0) return false; // Mirrored
            for(int k=5;k<N;k+=10) {
                if(mod(k*(a+t-u))!=0&&mod(k*(a+u-t))!=0) continue;
                if(mod(k*a)==q) return false;
                if(!((mod(k*t)==0 && mod(k*(a+u))==0)||
                     (mod(k*u)==0 && mod(k*(a+t))==0))) return false;
            }
        }
        return true;
    }
    void maps() {
        sides=0;
        for(int x=0;x<q;x++) {
            if(x%m==0)sides|=bit(x);
            image[x]=0;
            for(int i=0;i<4;i++) {
                int y=mod(sign[i]*x+g[i]);
                sg[i][x]=y<q?1:-1;
                dst[i][x]=y%=q;
                src[i][y]=x;
                image[x]|=bit(y);
            }
        }
    }
    // The real linear relation graph in Orientations must have two independent
    // constraints on the angle variables for B,C even with all allowed columns.
    bool rank2(setbits inputs) const {
        int known=1;
        Vec values[maxM]{};
        Vec eq{};
        for(;;) {
            int old=known;
            for(setbits a=inputs;a;a&=a-1) {
                int x=firstbit(a);
                for(int i=1;i<4;i++) {
                    int j=x%m,k=dst[i][x]%m,s=sign[i];
                    if(!(known>>j&1)&&!(known>>k&1)) continue;
                    if(!(known>>j&1)) {
                        values[j]={s*(values[k].x-(i==2)),s*(values[k].y-(i==3))};
                        known|=1<<j;
                    } else {
                        Vec v{s*values[j].x+(i==2),s*values[j].y+(i==3)};
                        if(!(known>>k&1)) {known|=1<<k;values[k]=v;}
                        else {
                            Vec u{v.x-values[k].x,v.y-values[k].y};
                            if(eq.x*u.y!=eq.y*u.x) return true;
                            if(u.x||u.y)eq=u;
                        }
                    }
                }
            }
            if(old==known) return false;
        }
    }
    // A demand ±1 at each exterior normal, zero at all other directions.
    // Bareiss over the integer signed incidence matrix, with column L1 ≤4.
    bool consistent(setbits targets,setbits inputs) const {
        ll a[limit][limit+1]={};
        int n=0,k=0,id[maxM*5];
        for(setbits z=targets;z;z&=z-1)id[firstbit(z)]=n++;
        for(setbits z=inputs;z;z&=z-1) {
            int x=firstbit(z);
            for(int i=0;i<4;i++) a[id[dst[i][x]]][k]+=sg[i][x];
            k++;
        }
        for(int x=0;x<q;x+=m)a[id[x]][k]=(x/m)%2?-1:1;
        int r=0;
        ll old=1;
        for(int j=0;j<k && r<n;j++) {
            int t=r;
            while(t<n&&!a[t][j]) t++;
            if(t==n)continue;
            if(t!=r)for(int h0=j;h0<=k;h0++)swap(a[t][h0],a[r][h0]);
            ll pivot=a[r][j];
            for(int i=r+1;i<n;i++)for(int s=j+1;s<=k;s++) {
                ll z=pivot*a[i][s]-a[i][j]*a[r][s];
                assert(z%old==0);
                a[i][s]=z/old;
            }
            old=pivot;r++;
        }
        for(int i=r;i<n;i++)if(a[i][k])return false;
        return true;
    }
};
struct Search:Phase {
    unordered_set<setbits,Hash> seen;
    ll visits=0,coverage=0,angles=0,signedok=0,phases=0,phaseok=0;
    void grow(setbits v) {
        if(weight(v)>limit||!seen.insert(v).second)return;
        visits++;
        setbits xset=0;
        for(setbits z=v;z;z&=z-1) {
            int x=firstbit(z);
            if(!(image[x]&~v))xset|=bit(x);
        }
        // Each outside direction needs a tile edge. Each purely interior
        // direction needs two distinct placements to face one another.
        for(setbits z=v;z;z&=z-1) {
            int y=firstbit(z),hits=0;
            for(int i=0;i<4;i++) hits+=int((xset>>src[i][y])&1);
            if(hits>=(y%m?2:1))continue;
            for(int i=0;i<4;i++) {
                int x=src[i][y];
                if(!(xset&bit(x)))grow(v|image[x]);
            }
            return;
        }
        coverage++;
        if(rank2(xset)) {
            angles++;
            if(consistent(v,xset)) {
                signedok++;
                printf("%d %d %d %d %d %d",m,kind,h,b,c,weight(v));
                for(setbits z=v;z;z&=z-1)printf(" %d",firstbit(z));
                putchar('\n');
            }
        }
        // Here connectivity is modulo tenth roots as in Orientations.md,
        // not just along edges incident at precisely the same direction.
        setbits classes=0;
        for(setbits z=v;z;z&=z-1) classes|=sides<<(firstbit(z)%m);
        for(setbits z=classes;z;z&=z-1) {
            int y=firstbit(z);
            for(int i=0;i<4;i++) {
                int x=src[i][y];
                if(!(xset&bit(x)))grow(v|image[x]);
            }
        }
    }
    void run(int mm) {
        for(int f=0;f<4;f++)for(int t=0;t<(f<2?2:1);t++)
        for(int i=0;i<10*mm;i++)for(int j=0;j<(f<2?2:10)*mm;j++) {
            setup(mm,f,f<2?2*mm*(t+1):0,i,j);
            if(!canonical()||!admissible())continue;
            phases++;
            maps();seen.clear();
            ll before=signedok;
            grow(sides);
            phaseok+=signedok!=before;
        }
        fprintf(stderr,"m=%d phases=%lld states=%lld covering=%lld rank2=%lld balanced=%lld phases_left=%lld\n",
                mm,phases,visits,coverage,angles,signedok,phaseok);
    }
};
#ifndef COMPASS_EMBED
int main(int argc,char **argv) {
    int start=argc>1?atoi(argv[1]):1,stop=argc>2?atoi(argv[2]):maxM;
    assert(1<=start&&start<=stop&&stop<=maxM);
    for(int m=start;m<=stop;m++){Search a;a.run(m);}
}
#endif
