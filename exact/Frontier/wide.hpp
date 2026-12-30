// Up to seven words for 385 directions, or one for the tenth-root subproblem.
struct setbits {
    static constexpr int nw=(5*maxM+63)/64;
    uint64_t x[nw]={};
    constexpr setbits(uint64_t a=0){x[0]=a;}
    explicit operator bool()const{for(auto a:x)if(a)return true;return false;}
    bool operator==(setbits v)const{
        for(int i=0;i<nw;i++)if(x[i]!=v.x[i])return false;
        return true;
    }
    setbits operator~()const{
        setbits v;
        for(int i=0;i<nw;i++)v.x[i]=~x[i];
        return v;
    }
    setbits operator|(setbits v)const{
        for(int i=0;i<nw;i++)v.x[i]|=x[i];
        return v;
    }
    setbits operator&(setbits v)const{
        for(int i=0;i<nw;i++)v.x[i]&=x[i];
        return v;
    }
    setbits& operator|=(setbits v){return *this=(*this|v);}
    setbits& operator&=(setbits v){return *this=(*this&v);}
    setbits operator-(int step)const{
        assert(step==1);
        setbits v=*this;
        for(auto& a:v.x)if(a--)break;
        return v;
    }
    setbits operator<<(int shift)const{
        assert(shift>=0&&shift<64*nw);
        setbits v;
        int w=shift/64,s=shift%64;
        for(int i=w;i<nw;i++) {
            v.x[i]=x[i-w]<<s;
            if(s&&i>w)v.x[i]|=x[i-w-1]>>(64-s);
        }
        return v;
    }
};
int weight(setbits v) {
    int n=0;
    for(auto a:v.x)n+=__builtin_popcountll(a);
    return n;
}
int firstbit(setbits v) {
    for(int i=0;i<v.nw;i++)if(v.x[i])return i*64+__builtin_ctzll(v.x[i]);
    abort();
}
setbits bit(int i){return setbits(1)<<i;}
struct Hash {
    size_t operator()(setbits v)const {
        uint64_t h=0;
        for(auto a:v.x)h=h*0x9e3779b97f4a7c15ULL+a;
        return h^(h>>29);
    }
};
