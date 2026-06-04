#include <bits/stdc++.h>
using namespace std;

int n;
int x[25], y[25];
float d[25][25];
float dp[20][1 << 20];

int main() {
    scanf("%d", &n);
    for (int i = 0; i < n; i++)
        scanf("%d %d", &x[i], &y[i]);

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            float dx = x[i] - x[j], dy = y[i] - y[j];
            d[i][j] = sqrtf(dx * dx + dy * dy);
        }

    int full = (1 << n) - 1;

    for (int u = 0; u < n; u++)
        for (int mask = 0; mask <= full; mask++)
            dp[u][mask] = 1e9f;

    dp[0][1] = 0.0f;

    for (int mask = 1; mask <= full; mask++) {
        if (!(mask & 1)) continue;
        for (int u = 0; u < n; u++) {
            if (!(mask & (1 << u))) continue;
            float val = dp[u][mask];
            if (val >= 1e8f) continue;
            int rem = (~mask) & full;
            for (int tmp = rem; tmp; tmp &= tmp - 1) {
                int v = __builtin_ctz(tmp);
                int nmask = mask | (1 << v);
                float nd = val + d[u][v];
                if (nd < dp[v][nmask])
                    dp[v][nmask] = nd;
            }
        }
    }

    float ans = 1e9f;
    for (int u = 1; u < n; u++)
        if (dp[u][full] < 1e8f)
            ans = min(ans, dp[u][full] + d[u][0]);

    printf("%.2f\n", (double)ans);
    return 0;
}
