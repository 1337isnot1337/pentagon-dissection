// Enumerate multiplicities and incidences of entire supporting lines.
#define COMPASS_EMBED
#include "directions.cpp"
#include <vector>
#include <string>
#include <map>
#include <functional>
using List=array<int,limit>;
using Images=array<List,4>;

struct Supports: Phase {
    setbits v=0,xset=0;
    int n=0,dcount=0,ns=0,nt=0;
    List dir{},D{},np{},na{},start{},srcstart{},sourcedir{},targetdir{},ext{},outward{};
    int idx[maxM*5]={};
    Images incoming{},imageid{},face{};
    ll masks=0,mults=0,assignments=0,corners=0,balance=0,positions=0;
    int phasecount=0;
    int axisSign(int x) const {return x%m==0&&(x/m)%2?-1:1;}
    int phi(int x,int i) const {return axisSign(x)*axisSign(dst[i][x])*sg[i][x];}
    // Rows are indexed by their normal directions. Side j is opposite vertex j.
    bool checkCorners() const {
        int possible=0;
        for(int j=0;j<5;j++) {
            int a=ext[start[idx[2*m*((j+2)%5)%q]]+np[idx[2*m*((j+2)%5)%q]]-1];
            int e=ext[start[idx[2*m*((j+3)%5)%q]]+np[idx[2*m*((j+3)%5)%q]]-1];
            possible+=!!(a&e);
        }
        return possible>=2;
    }
    bool signedLengths() const {
        ll a[limit][limit+1]={};
        for(int j=0;j<ns;j++)for(int i=0;i<4;i++)a[imageid[i][j]][j]+=face[i][j];
        for(int j=0;j<nt;j++)a[j][ns]=!!ext[j];
        int r=0;
        ll old=1;
        int pivotcol[limit]={};
        for(int j=0;j<ns&&r<nt;j++) {
            int t=r;
            while(t<nt&&!a[t][j])t++;
            if(t==nt)continue;
            swap(a[t],a[r]);
            ll p=a[r][j];
            for(int i=r+1;i<nt;i++) {
                for(int u=j+1;u<=ns;u++) {
                    __int128 z=__int128(p)*a[i][u]-__int128(a[i][j])*a[r][u];
                    assert(z%old==0);
                    a[i][u]=z/old;
                }
                a[i][j]=0;
            }
            old=p;pivotcol[r++]=j;
        }
        for(int i=r;i<nt;i++)if(a[i][ns])return false;
        // Back substitution scaled by the final pivot. This tests any signed
        // length fixed by the equations, leaving free signs unconstrained.
        bool fixed[limit]={};
        ll val[limit]={};
        for(int j=r-1;j>=0;j--) {
            int at=pivotcol[j];
            __int128 rhs=__int128(a[j][ns])*old;
            bool unique=true;
            for(int i=at+1;i<ns;i++)if(a[j][i]) {
                if(!fixed[i]) {unique=false;break;}
                rhs-=__int128(a[j][i])*val[i];
            }
            if(!unique)continue;
            assert(rhs%a[j][at]==0);
            val[at]=ll(rhs/a[j][at]);fixed[at]=true;
            if(outward[at] && (__int128(outward[at])*val[at]*old<=0||abs(val[at])>abs(old)))return false;
        }
        return true;
    }
    bool useful() {
        int pure[limit]={},shared[4][4]={};
        int whole=0;
        // Precisely one exterior line for the source template under I,H.
        // In the two singleton classes shared contacts occur only on one line.
        for(int j=0;j<ns;j++) {
            outward[j]=0;
            int ent=0;
            for(int i=0;i<4;i++) if(ext[imageid[i][j]]) {
                ent|=1<<i;
                if(outward[j] && face[i][j]!=outward[j])return false;
                outward[j]=face[i][j];
            }
            if((ent&3)==1||(ent&3)==2)return false;
            if(ent) {
                for(int i=0;i<4;i++)if(ent>>i&1) {
                    for(int v2=max(i+1,2);v2<4;v2++)
                        if((ent>>v2&1)&&++shared[i][v2]>1)return false;
                }
                for(int i=0;i<4;i++)pure[imageid[i][j]]|=1<<(1+outward[j]*face[i][j]);
            } else for(int i=0;i<4;i++)pure[imageid[i][j]]|=5;
        }
        for(int i=0;i<nt;i++) {
            if(!ext[i]) {
                if(pure[i]!=5)return false;
            } else if(__builtin_popcount(ext[i])==1) {
                if(whole&ext[i])return false;
                whole|=ext[i];
            }
        }
        return checkCorners();
    }
    bool geometry();
    void finish() {
        assignments++;
        if(!useful())return;
        corners++;
        if(!signedLengths())return;
        balance++;
        if(geometry())positions++;
#ifndef COMPASS_SAVE_SIGNED
        else return;
#endif
        // Geometry records retain the oriented target line table and its
        // images. This is an input to the next filter, never a solution.
        printf("%d %d %d %d %d %d %d",m,kind,h,b,c,ns,nt);
        for(int i=0;i<nt;i++)printf(" %d",targetdir[i]);
        for(int i=0;i<4;i++)for(int j=0;j<ns;j++)printf(" %d",imageid[i][j]);
        putchar('\n');
    }
    // In a target direction, a placement contributes its parallel supports
    // in either increasing or decreasing order according to the normal sign.
    void assign(int t,int i,int got,int doubled,int sideset) {
        if(t==n){finish();return;}
        int y=dir[t], total=(1<<np[t])-1,outer=(y%m?0:1<<(np[t]-1));
        if(i==4) {
            if(got!=total||(doubled|outer)!=total)return;
            if(outer)ext[start[t]+np[t]-1]=sideset;
            assign(t+1,0,0,0,0);
            return;
        }
        int x=incoming[i][t], k=x<0?0:na[x];
        if(k==0){assign(t,i+1,got,doubled,sideset);return;}
        int s=phi(dir[x],i);
        for(int j=total;j;j--) {
            if(__builtin_popcount(j)!=k)continue;
            int first=srcstart[x]+(s==1?0:k-1), p=first;
            for(int g=j;g;g&=g-1) {
                int a=start[t]+__builtin_ctz(g);
                imageid[i][p]=a;face[i][p]=s;p+=s;
            }
            assign(t,i+1,got|j,doubled|(j&got),sideset|((j&outer)?1<<i:0));
        }
    }
    void sourceMult(int j,int cnt) {
        if(j==dcount) {
            ns=cnt;
            for(int t=0;t<n;t++) {
                int total=dir[t]%m==0;
                for(int i=0;i<4;i++)if(incoming[i][t]>=0)total+=na[incoming[i][t]];
                if(total<2*np[t])return;
            }
            mults++;
            ext.fill(0);
            assign(0,0,0,0,0);return;
        }
        int t=D[j],x=dir[t],top=nt;
        for(int i=0;i<4;i++)top=min(top,np[idx[dst[i][x]]]);
        srcstart[t]=cnt;
        for(int u=1;u<=top;u++) {
            sourcedir[cnt+u-1]=x;
            na[t]=u;
            sourceMult(j+1,cnt+u);
        }
    }
    void targetMult(int j,int rem,int cnt) {
        if(j==n) {nt=cnt;sourceMult(0,0);return;}
        start[j]=cnt;
        for(int k=1;k<=1+rem;k++) {
            targetdir[cnt+k-1]=dir[j];
            np[j]=k;
            targetMult(j+1,rem+1-k,cnt+k);
        }
    }
    void process(setbits mask) {
        for(int j=0;j<n;j++) {
            int t=dir[j],a=0;
            for(int i=0;i<4;i++) {
                int x=src[i][t];
                incoming[i][j]=mask&bit(x)?idx[x]:-1;
                a+=incoming[i][j]>=0;
            }
            if(a<(t%m?2:1))return;
        }
        if(!rank2(mask)||!consistent(v,mask))return;
        masks++;
        xset=mask;dcount=0;
        for(int j=0;j<n;j++)if(mask&bit(dir[j]))D[dcount++]=j;
        targetMult(0,limit-n,0);
    }
    bool read() {
        int mm,type,hh,bb,cc;
        if(scanf("%d%d%d%d%d%d",&mm,&type,&hh,&bb,&cc,&n)!=6)return false;
        assert(n>=5&&n<=limit&&mm>=1&&mm<=maxM);
        setup(mm,type,hh,bb,cc);maps();
        v=0;setbits all=0;
        for(int i=0;i<n;i++) {
            int x;
            if(scanf("%d",&x)!=1)abort();
            assert(x>=0&&x<q);
            dir[i]=x;v|=bit(x);idx[x]=i;
        }
        assert(!(sides&~v)&&weight(v)==n);
        for(int i=0;i<n;i++)if(!(image[dir[i]]&~v))all|=bit(dir[i]);
        phasecount++;
        for(setbits u=all;u;u=(u-1)&all)process(u);
        return true;
    }
};
#ifndef COMPASS_GEOMETRY
bool Supports::geometry(){return true;}
#else
#include "geometry.hpp"
#endif
#ifndef COMPASS_EMBED_SUPPORTS
int main() {
    Supports a;
    while(a.read()){}
    fprintf(stderr,"records=%d masks=%lld multiplicities=%lld assignments=%lld corner_tests=%lld signed_ok=%lld geometry_ok=%lld\n",
            a.phasecount,a.masks,a.mults,a.assignments,a.corners,a.balance,a.positions);
}
#endif
