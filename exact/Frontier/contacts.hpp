// For m=1 every source direction has total signed length 1/2.
// Prepare a short list of complete exterior incidences, then test the
// source multiplicities and the cost of the required non-exterior lines.
struct Schedules {
    struct Plan {
        int contacts[5]={};
        int negative=0;
    };
    int Q=0,P=0;
    vector<Plan> plans;
    using Live=array<uint64_t,6>;
    Live allowed[5][limit+1][16];
    int prefix[5][limit+1][5];
    int allocated=0,kept=0,hits=0;
    template<class State>
    void setup(const State& st) {
        assert(st.n==5&&st.m==1);
        for(int x=0;x<5;x++)assert(st.dir[x]==x);
        Q=st.g[2]%2?2:3;P=5-Q;
        assert(st.g[P]%2==0&&st.g[Q]%2==1);
        plans.clear();
        for(int a=0;a<32;a++)for(int b=0;b<32;b++) {
            Members base=st.extreme.base;
            for(int x=0;x<5;x++)if((a&b)>>x&1)base&=st.extreme.both[0][P][x];
            if(!base)continue;
            for(int c=0;c<32;c++) {
                Plan cur;cur.negative=c;
                Members possible=base;
                int code=0,full=0;
                uint64_t units[5]={};
                for(int t=0;t<5&&possible;t++) {
                    int mask=0;
                    for(int i=0;i<4;i++) {
                        int x=st.src[i][t],slot=i<2?a:i==P?b:c;
                        if(!(slot>>x&1))continue;
                        mask|=1<<i;
                        uint64_t bit=uint64_t(1)<<(x+5*(i==Q));
                        while(units[t]&bit)bit<<=10;
                        units[t]|=bit;
                    }
                    cur.contacts[t]=mask;
                    int j=3*t%5;
                    code|=st.drift.bits[j][mask];
                    possible&=st.extreme.side[j][mask];
                    if(__builtin_popcount(mask)==1) {
                        if(full&mask)possible=0;
                        full|=mask;
                    }
                    for(int u=0;u<t;u++)if(units[t]!=units[u]) {
                        auto common=units[t]&units[u];
                        if(common==units[t]||common==units[u])possible=0;
                    }
                }
                if(possible&st.drift.whole[code])plans.push_back(cur);
            }
        }
        assert(plans.size()<=384);
        allocated=kept=hits=0;
    }
    template<class State>
    bool accept(const State& st,const Plan& p,int id) {
        int lo[5]={},hi[5]={},need=0,fixed[5]={};
        uint64_t vars[5]={};
        for(int y=0;y<5;y++) {
            int interior=0,largest=0;
            for(int i=0;i<4;i++) {
                int x=st.src[i][y],n=st.na[x];
                int e=(p.contacts[y]>>i)&1;
                interior+=n-e;
                largest=max(largest,n-e);
                if(!e)continue;
                if(n==1) {
                    if(i==Q)return false;
                    fixed[y]++;continue;
                }
                bool shared=n==2&&(p.negative>>x&1);
                if(i!=Q&&shared)fixed[y]++;
                uint64_t bit=uint64_t(1)<<(x+5*(i==Q||shared));
                while(vars[y]&bit)bit<<=10;
                vars[y]|=bit;
            }
            if(vars[y]?fixed[y]>=2:fixed[y]!=2)return false;
            for(int j=0;j<y;j++) {
                if(vars[j]==vars[y]&&fixed[j]==fixed[y])continue;
                auto overlap=vars[j]&vars[y];
                if((overlap==vars[y]&&fixed[j]>=fixed[y])||
                   (overlap==vars[j]&&fixed[y]>=fixed[j]))return false;
            }
            lo[y]=largest+1;hi[y]=1+interior/2;
            need+=lo[y];
            if(lo[y]>hi[y]||need>limit)return false;
        }
        for(int y=0;y<5;y++) {
            int mask=p.contacts[y];
            for(int k=lo[y];k<=min(hi[y],lo[y]+limit-need);k++) {
                allowed[y][k][mask][id/64]|=uint64_t(1)<<(id%64);
                for(int j=0;j<=4;j++)prefix[y][k][j]|=1<<(mask&((1<<j)-1));
            }
        }
        return true;
    }
    template<class State>
    bool prepare(const State& st) {
        assert(st.n==5&&st.dcount==5);
        for(int x=0;x<5;x++)assert(st.known[x]&&st.value[x]*2==st.den);
        for(auto& row:prefix)for(auto& item:row)for(int& a:item)a=0;
        for(auto& row:allowed)for(auto& item:row)for(auto& a:item)a.fill(0);
        int count=0;
        for(int i=0;i<int(plans.size());i++)count+=accept(st,plans[i],i);
        allocated++;kept+=count>0;hits+=count;
        return count>0;
    }
    bool use(int t,int k,int mask,Live& live)const {
        uint64_t any=0;
        for(int j=0;j<int(live.size());j++) {
            live[j]&=allowed[t][k][mask][j];
            any|=live[j];
        }
        return any!=0;
    }
};
