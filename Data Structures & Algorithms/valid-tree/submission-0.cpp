class Solution {
        vector<int> parent;

            int find(int x) {
                    while (parent[x] != x) {
                                parent[x] = parent[parent[x]];  // path halving
                                            x = parent[x];
                                                    }
                                                            return x;
                                                                }

                                                                public:
                                                                    bool validTree(int n, vector<vector<int>>& edges) {
                                                                            if ((int)edges.size() != n - 1) return false;

                                                                                    parent.resize(n);
                                                                                            for (int i = 0; i < n; i++) parent[i] = i;

                                                                                                    for (auto& e : edges) {
                                                                                                                int a = find(e[0]);
                                                                                                                            int b = find(e[1]);
                                                                                                                                        if (a == b) return false;
                                                                                                                                                    parent[a] = b;
                                                                                                                                                            }
                                                                                                                                                                    return true;
                                                                                                                                                                        }
                                                                                                                                                                        };
