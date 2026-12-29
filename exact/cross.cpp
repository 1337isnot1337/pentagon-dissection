// Two perpendicular mirrors, after one is aligned.  Adapted from
// https://github.com/1337isnot1337/pentagon-dissection/blob/4e31176d6c82623bbb3fc6d5a0534d3d257b94b7/exact/panes.cpp
// The images of T are now F(p)=a+W(p) and G(p)=a-conj(W(p)).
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
struct Test {
    Disk a,c;
    I co,si,dr;
    I h0,h1,h2;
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
        h0=I(h+b+rb+1)*D;
        h1=I(h)*D+I(u)*(b+rb)+2*D;
        h2=I(h)*(D-b+rb)+2*D;
    }
    Disk rotate(Disk p,int sign) const {
        require(abs(p.x)<=32768*D && abs(p.y)<=32768*D && p.e<=32768*D);
        I x=I((I(p.x)*co-sign*I(p.y)*si)/D);
        I y=I((I(p.y)*co+sign*I(p.x)*si)/D);
        return {x,y,p.e+up(I(dr)*norm(p.x,p.y))+2};
    }
    Disk W(Disk p) const { return c+rotate(p,1); }
    Disk inverse(Disk d) const { return rotate(d-c,-1); }
    bool fits(Disk d) const {
        I x=abs(d.x), y=abs(d.y);
        I slack=I(d.e)*D+x+y;
        return I(x)*D<=h0+slack && I(h)*x+I(w)*y<=h2+slack
               && I(u)*x+I(v)*y<=h1+slack;
    }
    bool first(Disk p) const { return fits(W(p)) || fits(W(p.bar())); }

    // The line F(R) meets Re x=-h strictly between the projected heights
    // of G(1) and G(z). If the first two colors are impossible here, the
    // reflected side has to be exactly the segment from G(1) to G(z).
    bool pinned() const {
        if (a.x+a.e>=0 || co-dr<D/4) return false;
        I t=I(I(-h-a.x-c.x)*D/co);
        I dt=1+up(I(1+a.e+c.e)*D+I(dr)*(abs(t)+1),co-dr);
        Disk x=W({t,0,dt});
        x.x=-h;
        x.e+=1;
        if (abs(x.y)+x.e>=w-1) return false;
        Disk top=W(B), bottom=W(A);
        if (top.y-top.e<=x.y+x.e || bottom.y+bottom.e>=x.y-x.e) return false;
        return !first(x);
    }

    // A bit mask: bit 0 permits zero, bit 1 permits one. The returned
    // values refer to the first term of row 'parent', or feasibility if
    // parent=4. A root sample is approached through P at a+d.
    int link(Disk d,int parent,int depth,const Disk* root=nullptr) const {
        Disk p=root ? *root : a+d, q=a-d;
        bool kin=fits(d);
        int states=kin ? 3 : 1; // candidate values of 1_C(a+d)
        int out[2]={3,3};
        for (int k=0;k<4;k++) {
            // Rows 0 and 1 are at p and q. Rows 2 and 3 are the two
            // reflected preimages of a+d and a+bar(d), respectively.
            if (k>=2 && !kin) {
                if (k==parent) out[0]=1;
                continue;
            }
            int x[2];
            for (int s=0;s<2;s++) {
                if (k==parent && s==0) {
                    x[s]=3;
                    continue;
                }
                Disk t;
                if (k<2) {
                    t=k==0 ? p : q;
                    if (s) t=t.bar();
                } else {
                    Disk b=k==2 ? d : d.bar();
                    t=inverse(s ? -b.bar() : b);
                }
                if (!possible(t) || (k<2 && !fits(W(t)))) x[s]=1;
                else if (!depth) x[s]=3;
                else if (k<2) x[s]=link(W(t),2,depth-1);
                else x[s]=link(t-a,0,depth-1);
            }
            // Masks on x[0] under sum=0 and sum=1.
            int none=(x[0]&1) && (x[1]&1) ? 1 : 0;
            int one=((x[0]&2) && (x[1]&1) ? 2 : 0)
                   | ((x[0]&1) && (x[1]&2) ? 1 : 0);
            bool in=k==0 ? (root || inside(p)) : k==1 && inside(q);
            for (int y=0;y<2;y++) if (states&(1<<y)) {
                int m=k<2 ? (y ? none : one|(in ? 0 : none)) : (y ? one : none);
                if (!m) states&=~(1<<y);
                if (k==parent) out[y]=m;
            }
            if (!states) return 0;
        }
        return (states&1 ? out[0] : 0) | (states&2 ? out[1] : 0);
    }

    // A positive tag records a local exclusion. All samples use exact
    // pentagon points with a rounding disk, never a grid approximation to P.
    bool rejects(int tag,const vector<Disk>& samples) const {
        if (tag==1) return pinned();
        if (tag==2) {
            if (!fits(W(B))) return true;
            // z belongs to T.  For a<0 the other T vertex must be 1,
            // for a>=0 it must be z^2. Their two mirrors and T exhaust
            // all corners except the ones that have to fit in the union.
            if (a.x+a.e<0 && (!fits(W(A)) || !fits(C-a))) return true;
            if (a.x-a.e>=0 && (!fits(W(C)) || !fits(A-a))) return true;
            for (Disk p:{A,C,L}) if (!fits(p-a) && !first(p)) return true;
            return false;
        }
        require(tag>=1000 && tag<5000);
        int depth=tag/1000-1, index=tag%1000;
        if (index==0)
            return !(link(B-a,0,depth,&B)&2) || !(link(W(B),2,depth)&2);
        if (index<=int(samples.size())) {
            Disk p=samples[index-1];
            return !link(p-a,4,depth,&p);
        }
        if (index==300) {
            if (a.x+a.e>=0 && a.x-a.e<0) return false;
            Disk vertex=a.x+a.e<0 ? A : C;
            return !(link(vertex-a,0,depth,&vertex)&2) || !(link(W(vertex),2,depth)&2);
        }
        if (index>=401 && index<=433) {
            // F(t) lies on the fixed line of J.  A disk centered at t
            // cannot belong almost everywhere to T.
            Disk t=inverse({0,(index-417)*(D/16),0});
            return !(link(t-a,0,depth)&1);
        }
        require(index>=201 && index<=228);
        Disk d=W({(index-213)*(D/16),0,0});
        return fits(d) && !(link(d,2,depth)&1);
    }

    // Only the order and choice of tests depend on these heuristics.
    int find(const vector<Disk>& samples,int level) const {
        for (int tag:{2,1,1000,1300,1001,1002,1003})
            if (rejects(tag,samples)) return tag;
        if (level<12) return 0;
        int n=level<18 ? 11 : level<28 ? 35 : int(samples.size());
        for (int i=201;i<=228;i+=level<25 ? 4 : 1)
            if (rejects(1000+i,samples)) return 1000+i;
        for (int i=4;i<=n;i++) if (rejects(1000+i,samples)) return 1000+i;
        if (rejects(2000,samples)) return 2000;
        if (rejects(2300,samples)) return 2300;
        for (int i=401;i<=433;i+=level<25 ? 4 : 1)
            if (rejects(1000+i,samples)) return 1000+i;
        for (int i=1;i<=min(n,level<31 ? 11 : 35);i++)
            if (rejects(2000+i,samples)) return 2000+i;
        if (level>=22 && level%4==3) {
            if (rejects(3000,samples)) return 3000;
            if (rejects(3300,samples)) return 3300;
            for (int i=401;i<=433;i++) if (rejects(3000+i,samples)) return 3000+i;
            for (int i=201;i<=228;i++) if (rejects(3000+i,samples)) return 3000+i;
            for (int i=1;i<=n;i++) if (rejects(3000+i,samples)) return 3000+i;
            if (level>=30)
                for (int i=0;i<=(level<43 ? 18 : n);i++)
                    if (rejects(4000+i,samples)) return 4000+i;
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
        ++counts[tag==1 ? 0 : tag==2 ? 1 : tag%1000==0 ? 2 : tag%1000<201 ? 3 : 4];
        return;
    }
    ++counts[5];
    if (level==66 || counts[5]>3000000) {
        cerr<<"unresolved";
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
    cover({{0,0,0,0},{D,D,2*D,2*D}},samples,mode);
    if (mode==CHECK) require((cin>>ws).eof());
    I leaves=0;
    for (int i=0;i<5;i++) {
        cerr<<array<const char*,5>{"edge","support","corner","samples","axis"}[i]
            <<" "<<counts[i]<<"\n";
        leaves+=counts[i];
    }
    require(leaves==counts[5]+1);
    cerr<<"leaves "<<leaves<<", boxes "<<leaves+counts[5]<<", depth "<<last<<"\n";
    cerr<<"Every surviving tiling would have G(x) = z^3 conj(x), a forbidden triple.\n";
}
