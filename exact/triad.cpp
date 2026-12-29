// I,S,F,JF with S conjugation, F(p)=a+W(p), J(a+d)=a+exp(2 pi i/3) conj(d).
// D3 preserves V=FT union JFT. Adapted from the integer box verifier at
// https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/cross.cpp
// Use a C++17 compiler. All bounds are integral multiples of 1/D.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <string>
#include <vector>

using namespace std;
using I = int64_t;
constexpr I D = I(1) << 19;
constexpr I h = 424157, u = h-D/2, w = 308169, v = 498628;
constexpr I DD = I(D)*D;
constexpr I square(I a) { return I(a)*a; }
constexpr I poly(I x) { return 4*square(x)-2*I(x)*D-DD; }
static_assert(poly(h)<0 && poly(h+1)>0);
static_assert(square(4*h+3)-2*I(4*h+3)*D-4*DD<0); // h + 3/4 below D cos(36 deg)
static_assert(square(w-1)+square(h+1)<DD && 16*square(w+1)+square(4*h+3)>16*DD);
static_assert(square(v-1)+square(u+1)<DD && square(v+1)+square(u)>DD);

void require(bool ok) {
    if (!ok) {
        cerr<<"arithmetical range or input failure\n";
        exit(2);
    }
}
I up(I n, I d=D) {
    require(n>=0 && d>0);
    I a=(n+d-1)/d;
    require(a<=32768*D);
    return I(a);
}
I norm(I x,I y) {
    x=abs(x);y=abs(y);
    if (y>x) swap(x,y);
    return x+(5*y+11)/12;
}
struct Disk {
    I x,y,e;
    Disk operator+(Disk b) const { return {x+b.x,y+b.y,e+b.e}; }
    Disk operator-(Disk b) const { return {x-b.x,y-b.y,e+b.e}; }
    Disk operator-() const { return {-x,-y,e}; }
    Disk bar() const { return {x,-y,e}; }
};
constexpr Disk O{0,0,0}, A{D,0,0}, B{u,v,2}, C{-h,w,2}, L{-h,0,1};

Disk interp(Disk p, Disk q, I i, I n) {
    // (i*p+(n-i)*q)/n
    require(i>=0 && i<=n && n>0 && n<=64);
    return {(i*p.x+(n-i)*q.x)/n,(i*p.y+(n-i)*q.y)/n,
            max(p.e,q.e)+2};
}

// Upper or lower bound on max_j Re(-z^j x)-h, in units 1/D^2.
I excess(Disk p, int side) {
    I f=max(-I(p.x)*D, max(I(h)*p.x+I(w)*abs(p.y),
                                -I(u)*p.x+I(v)*abs(p.y)));
    I err=I(p.e)*D+abs(p.x)+abs(p.y)+D;
    return f-I(h)*D+side*err;
}
bool possible(Disk p) { return excess(p,-1)<=0; }
bool inside(Disk p) { return excess(p,1)<0; }

struct Box {
    array<I,4> mid,rad;
};
int hemisphere=1;
constexpr I T=454046;
static_assert(4*square(T)<3*DD && 4*square(T+1)>3*DD);
struct Test {
    Disk a,c;
    I co,si,dr;
    explicit Test(const Box& t) {
        auto [q,b,j,k]=t.mid;
        auto [rq,rb,rj,rk]=t.rad;
        require(abs(q)+rq<=D && abs(b)+rb<=D && abs(j)+rj<=2*D && abs(k)+rk<=2*D);
        a={b,0,rb}; c={j,k,norm(rj,rk)};
        I den=DD+square(q);
        co=I((DD-square(q))*D/den);
        si=I(2*DD*q/den);
        // 1+2t^2/5 <= sqrt(1+t^2) on [-1,1].
        dr=up(10*DD*rq,5*DD+2*square(q))+2;
        co*=hemisphere; si*=hemisphere;
    }
    Disk rotate(Disk p,int sign) const {
        require(abs(p.x)<=32768*D && abs(p.y)<=32768*D && p.e<=32768*D);
        I x=I((I(p.x)*co-sign*I(p.y)*si)/D);
        I y=I((I(p.y)*co+sign*I(p.x)*si)/D);
        return {x,y,p.e+up(I(dr)*norm(p.x,p.y))+2};
    }
    Disk W(Disk p) const { return c+rotate(p,1); }
    Disk inverse(Disk d) const { return rotate(d-c,-1); }
    static Disk turn(Disk t,int k) {
        require(k>=0 && k<3);
        if (!k)return t;
        require(abs(t.x)<=32768*D && abs(t.y)<=32768*D && t.e<=32768*D);
        I sine=k==1 ? T : -T;
        return {((-D/2)*t.x-sine*t.y)/D,((-D/2)*t.y+sine*t.x)/D,
                t.e+up(norm(t.x,t.y))+2};
    }
    static Disk mirror(Disk t) { return turn(t.bar(),1); }
    bool fits(Disk d) const {
        for(int k=0;k<3;k++) if(!possible(a+turn(d,k)))return false;
        return true;
    }
    // If t_k belongs to the template, it uniquely maximizes the
    // directions in the open normal cone of radius 36 degrees about n_k.
    bool mark(int k)const {
        Disk t=inverse(turn(A-a,k));
        if(!possible(t))return false;
        Disk n=rotate(turn(A,k),-1);
        for(Disk p:{B,C}) {
            // The exact vectors n,p are units. Bound the dot product
            // using the error in n times 1, then |n_center| times p.e.
            I gap=n.x*p.x+n.y*p.y-(u+1)*D-n.e*D-norm(n.x,n.y)*p.e;
            Disk delta=t-p;
            if(gap>0 && max(abs(delta.x),abs(delta.y))>delta.e)return false;
        }
        return true;
    }

    // A bit mask: bit 0 permits zero, bit 1 permits one. The returned
    // values refer to the first term of row 'parent'. With parent 8
    // check feasibility, and with parent 9 also require that a+d is in V.
    int link(Disk d,int parent,int depth,const Disk* root=nullptr) const {
        bool kin=fits(d);
        int states=kin ? 3 : 1;
        if (parent==9) states&=2;
        int out[2]={3,3};
        for (int k=0;k<6;k++) {
            if (k>=3 && !kin) {
                if (k==parent) out[0]=1;
                continue;
            }
            Disk y=turn(d,k%3);
            Disk p=(k==0 && root) ? *root : a+y;
            int x[2];
            for (int s=0;s<2;s++) {
                if (k==parent && s==0) {
                    x[s]=3;
                    continue;
                }
                Disk t=k<3 ? (s ? p.bar() : p) : inverse(s ? mirror(y) : y);
                if (!possible(t) || (k<3 && !fits(W(t)))) x[s]=1;
                else if (!depth) x[s]=3;
                else if (k<3) x[s]=link(W(t),3,depth-1);
                else x[s]=link(t-a,0,depth-1);
            }
            int none=(x[0]&1) && (x[1]&1) ? 1 : 0;
            int one=((x[0]&2) && (x[1]&1) ? 2 : 0)
                   | ((x[0]&1) && (x[1]&2) ? 1 : 0);
            bool in=k<3 && ((k==0 && root) || inside(p));
            for (int j=0;j<2;j++) if (states&(1<<j)) {
                int m=k<3 ? (j ? none : one|(in ? 0 : none)) : (j ? one : none);
                if (!m) states&=~(1<<j);
                if (k==parent) out[j]=m;
            }
            if (!states) return 0;
        }
        return (states&1 ? out[0] : 0) | (states&2 ? out[1] : 0);
    }

    // A positive tag records a local exclusion. All samples use exact
    // pentagon points with a rounding disk, never a grid approximation to P.
    bool rejects(int tag,const vector<Disk>& samples) const {
        if (tag==1) {
            if (!fits(A-a)||!fits(W(B))||!fits(W(C))||!fits(W(L)))return true;
            // J exchanges 0 and 1 and fixes 2 on the tip triangle.
            return !mark(2)||(!mark(0)&&!mark(1));
        }
        require(tag>=1000 && tag<5000);
        int depth=tag/1000-1,index=tag%1000;
        if (index==0) return !link(A-a,9,depth,&A);
        if (index<=int(samples.size())) {
            Disk p=samples[index-1];
            return !link(p-a,8,depth,&p);
        }
        if (index>=300 && index<=302) {
            Disk t=index==300 ? B : index==301 ? C : L;
            return !(link(t-a,0,depth,&t)&2) || !(link(W(t),3,depth)&2);
        }
        if (index>=401 && index<=433) {
            I v0=(index-417)*(D/16);
            Disk l{v0,0,0}; Disk t=inverse(l+turn(l,1));
            return !(link(t-a,0,depth)&1);
        }
        require(index>=201 && index<=228);
        Disk d=W({(index-213)*(D/16),0,0});
        return fits(d) && !(link(d,3,depth)&1);
    }

    // Only the order and choice of tests depend on these heuristics.
    int find(const vector<Disk>& samples,int level) const {
        for(int tag:{1,1000,1300,1301,1302})if(rejects(tag,samples))return tag;
        if(level<12)return 0;
        for(int i=4;i<=(level<17 ? 11 : 35);i++)if(rejects(1000+i,samples))return 1000+i;
        for(int v:{2000,2300,2301,2302})if(rejects(v,samples))return v;
        if(level>=19)for(int i=201;i<=228;i++)if(rejects(1000+i,samples))return 1000+i;
        if(level>=19)for(int i=401;i<=433;i++)if(rejects(1000+i,samples))return 1000+i;
        if(level>=22 && level%3==1) {
            int n=level<30 ? 35 : int(samples.size());
            for(int i=4;i<=n;i++)if(rejects(2000+i,samples))return 2000+i;
            for(int v:{3000,3300,3301,3302})if(rejects(v,samples))return v;
            for(int i=201;i<=228;i++)if(rejects(2000+i,samples))return 2000+i;
            for(int i=401;i<=433;i++)if(rejects(2000+i,samples))return 2000+i;
            if(level>=31)for(int v:{4000,4300,4301,4302})if(rejects(v,samples))return v;
        }
        return 0;
    }
};

I counts[6]={};
int last=0;
enum Mode { SEARCH, EMIT, CHECK };
void cover(Box t,const vector<Disk>& samples,Mode mode,int level=0) {
    last=max(last,level);
    int tag=0;
    if (mode==CHECK) {
        require(bool(cin>>tag));
        require(!tag || Test(t).rejects(tag,samples));
    } else {
        tag=Test(t).find(samples,level);
        if (mode==EMIT) cout<<tag<<"\n";
    }
    if (tag) {
        ++counts[tag==1 ? 0 : tag%1000==0 ? 1 : tag%1000/100==3 ? 2 : tag%1000<201 ? 3 : 4];
        return;
    }
    ++counts[5];
    if (level==66 || counts[5]>3000000) {
        cerr<<"unresolved "<<hemisphere;
        for (auto i:t.mid) cerr<<" "<<i;
        for (auto i:t.rad) cerr<<" "<<i;
        cerr<<"\n";
        exit(1);
    }
    int j=int(max_element(t.rad.begin(),t.rad.end())-t.rad.begin());
    require(t.rad[j]>0 && t.rad[j]%2==0);
    t.rad[j]/=2;
    t.mid[j]-=t.rad[j];
    cover(t,samples,mode,level+1);
    t.mid[j]+=2*t.rad[j];
    cover(t,samples,mode,level+1);
}

int main(int argc,char** argv) {
    Mode mode=SEARCH;
    if (argc!=1) {
        require(argc==2);
        if (string(argv[1])=="--emit") mode=EMIT;
        else if (string(argv[1])=="--check") mode=CHECK;
        else return 2;
    }
    vector<Disk> samples={A,C,L};
    for (int n:{2,4,8,16}) {
        for (int i=1;i<n;i+=2) {
            for (auto [p,q]:{make_pair(B,A),make_pair(B,C),make_pair(C,L),
                             make_pair(A,L),make_pair(B,L),make_pair(A,C),
                             make_pair(B,O),make_pair(C,O)})
                samples.push_back(interp(p,q,i,n));
        }
    }
    for(int h0:{1,-1}) {
        hemisphere=h0;
        cover({{0,D/4,0,0},{D,D/4,2*D,2*D}},samples,mode);
    }
    if (mode==CHECK) require((cin>>ws).eof());
    I leaves=0;
    for (int i=0;i<5;i++) {
        cerr<<array<const char*,5>{"support","tip","corner","samples","axis"}[i]
            <<" "<<counts[i]<<"\n";
        leaves+=counts[i];
    }
    require(leaves==counts[5]+2);
    cerr<<"leaves "<<leaves<<", boxes "<<leaves+counts[5]<<", depth "<<last<<"\n";
    cerr<<"No tiling with a pentagon mirror and a second pairing mirror at 60 degrees.\n";
}
