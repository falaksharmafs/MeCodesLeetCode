class Solution {
public:
    int climbStairs(int n, vector<int>& costs) {

        vector<long long> t(n+1, LLONG_MAX);

        t[0] = 0;

        for(int i=1; i<=n; i++) {

            long long one = LLONG_MAX;
            long long two = LLONG_MAX;
            long long three = LLONG_MAX;

            one = t[i-1] + costs[i-1] + 1;

            if(i >= 2)
                two = t[i-2] + costs[i-1] + 4;

            if(i >= 3)
                three = t[i-3] + costs[i-1] + 9;

            t[i] = min({one, two, three});
        }

        return t[n];
    }
};