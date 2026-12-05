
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

    int n = getInt();
    vi a = getIntList(n);
    vi b = getIntList(n);

    vi minn;
    vi maxx;

    for(int i=0; i< n; i++){
        if (a[i] >= b[i]){
            minn.push_back(b[i]);
            maxx.push_back(a[i]);
        }else{
            minn.push_back(a[i]);
            maxx.push_back(b[i]);
        }
    }

    int k = 0;
    int mod = 998244353;


    for (int i=0; i<n-1; i++) {
        if (maxx[i] > minn[i+1]){
            k++;
        }
    }

    int ans = modPow(2, n-k, mod);
    cout << ans << "\n";

    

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
