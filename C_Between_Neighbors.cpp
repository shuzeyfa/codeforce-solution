
#include <bits/stdc++.h>
using namespace std;

// Type aliases
using ll = long long;
using vi = vector<int>;
using vll = vector<ll>;
using pii = pair<int, int>;

#define all(v) (v).begin(), (v).end()
#define rall(x) (x).rbegin(), (x).rend()
#define bisect_left(v, x) (int)(lower_bound((v).begin(), (v).end(), (x)) - (v).begin())
#define bisect_right(v, x) (int)(upper_bound((v).begin(), (v).end(), (x)) - (v).begin())

// Constants
const int MOD = 1e9 + 7;
const int INF = 1e9;
const ll LINF = 1e18;

// Input helpers
int getInt() {
    int x;
    cin >> x;
    return x;
}

ll getLL() {
    ll x;
    cin >> x;
    return x;
}

ll modPow(ll base, ll exp, ll mod) {
    ll ans = 1;

    while (exp > 0) {
        if (exp % 2 == 1) {
            ans = (ans * base) % mod;
        }

        base = (base * base) % mod;
        exp /= 2;
    }

    return ans;
}

string getStr() {
    string s;
    cin >> s;
    return s;
}

vi getIntList(int n) {
    vi a(n);
    for (auto &x : a) cin >> x;
    return a;
}

vll getLLList(int n) {
    vll a(n);
    for (auto &x : a) cin >> x;
    return a;
}

template <typename Container>
void print(const Container& a) {
    for (const auto& x : a) {
        cout << x << " ";
    }
    cout << "\n";
}


void solve() {

    vi temp = getIntList(2);
    int n = temp[0];
    int q = temp[1];
    vi l(n+1);

    set<pair<int,int>> s;
    for (int i = 1; i <= n; i++) {
        cin >> l[i];
        s.insert({l[i], i});
    }

    while (q--) {
        int type;
        cin >> type;

        if(type == 1) {

            int p, v;
            cin >> p >> v;


            s.erase({l[p], p});
            l[p] = v;
            s.insert({v, p});

        }else{
            
            int x;
            cin >> x;


            auto [mn, left] = *s.begin();
            auto [mx, right] = *s.rbegin();

            if (x < mn || x > mx) {
                cout << -1 << '\n';
                continue;
            }


            while (abs(left - right) > 1) {
                int mid = (left + right) / 2;
                if (l[mid] <= x) left = mid;
                else right = mid;
            }
            
            cout << min(left, right) << '\n';
        }
    }

}


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t; 

    while (t--) {
        solve();
    }

    return 0;
}
