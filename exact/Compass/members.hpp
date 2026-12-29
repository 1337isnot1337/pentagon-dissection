// At most two adjacent corners per placement. The two placements related by
// a symmetry have matching corner sets and preserve whole corners.
using Members = unsigned __int128;
struct CornerRules {
    Members all=0;
    Members side[5][16]={},at[5][16]={};
    int count=0;
    explicit CornerRules(int turn) {
        auto h=[&](int k){return turn?(k+turn)%5:(5-k)%5;};
        auto possible=[](int mask) {
            if(__builtin_popcount(mask)<=1)return true;
            for(int j=0;j<5;j++)if(mask==((1<<j)|(1<<((j+1)%5))))return true;
            return false;
        };
        for(int a=0;a<32;a++)if(possible(a))
        for(int b=0;b<32;b++)if(possible(b))
        for(int c=0;c<32;c++)if(possible(c)) {
            int mask[5]={};
            for(int j=0;j<5;j++) {
                if(a>>j&1) {mask[j]|=1;mask[h(j)]|=2;}
                if(b>>j&1)mask[j]|=4;
                if(c>>j&1)mask[j]|=8;
            }
            bool ok=true;
            for(int j=0;j<5;j++){
                if(!mask[j])ok=false;
                if((a>>j&1)&&((mask[j]==1)!=(mask[h(j)]==2)))ok=false;
            }
            if(!ok)continue;
            assert(count<128);
            Members id=Members(1)<<count++;
            all|=id;
            for(int j=0;j<5;j++) {
                at[j][mask[j]]|=id;
                for(int e=1;e<16;e++)
                    if((e&mask[(j+2)%5])&&(e&mask[(j+3)%5]))side[j][e]|=id;
            }
        }
        assert(count==(turn==0?76:turn==1?40:45));
    }
    static const CornerRules& forTurn(int turn) {
        static const CornerRules rules[3]={CornerRules(0),CornerRules(1),CornerRules(2)};
        assert(turn>=0&&turn<=2);
        return rules[turn];
    }
};
