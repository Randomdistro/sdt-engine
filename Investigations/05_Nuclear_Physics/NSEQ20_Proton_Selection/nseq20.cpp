// Run at repository root. Integer checks remain active under -DNDEBUG.
#include <sdt/nuclear.hpp>
#include <array>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
using sdt::nuclear::alpha_grammar;
using Key = std::pair<int,int>;
void check(bool ok, const char* msg) {
    if (!ok) throw std::runtime_error(msg);
}
auto counts(int z,int n) { return alpha_grammar(z,z+n); }
bool matches(int z,int n,int d,int t) {
    auto g=counts(z,n);
    return g.valid && g.n_d==d && g.n_t==t;
}
int main() {
    check(matches(2,2,0,0) && matches(3,3,1,0) && matches(3,4,0,1),"seed");
    check(!counts(4,3).valid && !matches(4,5,3,0),"negative controls");
    std::set<Key> grid, chart;
    for(int t=0;t<=116;++t) for(int d=0;d+t<=116;++d) {
        int z=2+d+t,n=2+d+2*t;
        check(grid.emplace(z,n).second && matches(z,n,d,t),"inverse");
    }
    for(int z=2;z<=118;++z) for(int n=0;n<=236;++n)
        check(counts(z,n).valid==grid.contains({z,n}),"domain");
    std::ifstream f("Datasets/nuclear/NUBASE2020.txt");
    check(f.good(),"NUBASE open");
    std::string s;
    while(std::getline(f,s)) {
        if(s.empty() || s.front()=='#') continue;
        check(s.size()>=8 && s[3]==' ',"format");
        if(s[7]!='0') continue;
        int a=std::stoi(s.substr(0,3)), z=std::stoi(s.substr(4,3));
        check(chart.emplace(z,a-z).second,"duplicate");
    }
    check(chart.contains({50,50}) && chart.contains({2,2}),"missing controls");
    struct Move {const char* name; int dz,dn,dd,dt;};
    constexpr Move moves[]={{"p",1,0,2,-1},{"D",1,1,1,0},{"n",0,1,-1,1},{"fixed-A",1,-1,3,-2}};
    int covered=0;
    for(auto k:chart) covered+=grid.contains(k);
    std::cout<<"COMPUTED grid "<<grid.size()<<" ground rows "<<chart.size()<<" in grid "<<covered<<'\n';
    for(auto m:moves) {
        int all=0,listed=0;
        for(auto [z,n]:grid) {
            Key next{z+m.dz,n+m.dn};
            if(!grid.contains(next)) continue;
            auto g=counts(z,n);
            check(matches(next.first,next.second,g.n_d+m.dd,g.n_t+m.dt),"move");
            ++all;
            listed+=chart.contains({z,n}) && chart.contains(next);
        }
        std::cout<<m.name<<" grid edges "<<all<<" chart edges "<<listed<<'\n';
    }
    std::cout<<"N Z A D T listed\n";
    for(int n:{49,50,51}) for(auto [z,k]:grid) if(k==n) {
        auto g=counts(z,n);
        check(g.n_d+2*g.n_t==n-2,"station budget");
        if(n==50 || !g.n_t) std::cout<<n<<' '<<z<<' '<<n+z<<' '<<g.n_d<<' '<<g.n_t<<' '<<chart.contains({z,n})<<'\n';
    }
}
