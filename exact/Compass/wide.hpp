// Small fixed-size direction sets. The largest column index for ten cuts
// is 5*38-1 = 189. No shift by the word size is needed.
struct setbits {
    uint64_t a,b,c;
    constexpr setbits(uint64_t l=0,uint64_t m=0,uint64_t h=0):a(l),b(m),c(h){}
    explicit operator bool() const {return a||b||c;}
    bool operator==(setbits y)const{return a==y.a&&b==y.b&&c==y.c;}
    setbits operator~()const{return {~a,~b,~c};}
    setbits operator|(setbits y)const{return {a|y.a,b|y.b,c|y.c};}
    setbits operator&(setbits y)const{return {a&y.a,b&y.b,c&y.c};}
    setbits& operator|=(setbits y){return *this=(*this|y);}
    setbits& operator&=(setbits y){return *this=(*this&y);}
    setbits operator-(int step)const{
        assert(step==1);
        return {a-1,b-(a==0),c-(!a&&!b)};
    }
    setbits operator<<(int shift)const{
        assert(shift>=0&&shift<192);
        if(shift>=128)return {0,0,a<<(shift-128)};
        if(shift>=64)return setbits(0,a,b)<<(shift-64);
        if(!shift)return *this;
        return {a<<shift,(b<<shift)|(a>>(64-shift)),(c<<shift)|(b>>(64-shift))};
    }
};
int weight(setbits b) {
    return __builtin_popcountll(b.a)+__builtin_popcountll(b.b)+__builtin_popcountll(b.c);
}
int firstbit(setbits b) {
    assert(b);
    if(b.a)return __builtin_ctzll(b.a);
    if(b.b)return 64+__builtin_ctzll(b.b);
    return 128+__builtin_ctzll(b.c);
}
setbits bit(int i){return setbits(1)<<i;}
struct Hash {
    size_t operator()(setbits b)const{
        const uint64_t m=0x9E3779B97F4A7C15ull;
        uint64_t h=(b.a*m+b.b)*m+b.c;
        return h^(h>>29);
    }
};
