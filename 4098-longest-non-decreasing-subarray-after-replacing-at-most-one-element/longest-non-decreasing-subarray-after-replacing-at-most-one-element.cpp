class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        if (n <= 2) return n;

        vector<int> pref(n, 1), suff(n, 1);

        for (int i = 1; i < n; ++i) {
            if (nums[i] >= nums[i - 1]) {
                pref[i] = pref[i - 1] + 1;
            }
        }

        for (int i = n - 2; i >= 0; --i) {
            if (nums[i] <= nums[i + 1]) {
                suff[i] = suff[i + 1] + 1;
            }
        }

        int ans = max(1 + suff[1], pref[n - 2] + 1);
        for (int i = 0; i < n; ++i) {
            ans = max(ans, pref[i]);
        }

        for (int i = 1; i < n - 1; ++i) {
            ans = max(ans, max(pref[i - 1] + 1, 1 + suff[i + 1]));

            if (nums[i - 1] <= nums[i + 1]) {
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1]);
            }
        }

        return ans;
    }
};