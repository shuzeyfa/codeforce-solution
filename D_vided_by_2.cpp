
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

    double a;
    int b; 
    cin >> a >> b;

    if (2*a < b){
        cout << -1 << "\n";
        return;
    }

    double ans = 0;
    int count = 0;

    while (a > 0 && ans < b){
        ans += a;
        count += 1;
        a /= 2;
    }

    if (ans >= b){
        cout << count << "\n";
    }else{
        cout << -1 << "\n";
    }
}


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t; 

    while (t--) {
        solve();
    }

    return 0;
}
