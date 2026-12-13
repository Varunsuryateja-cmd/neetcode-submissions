class Solution {
        vector<int> parent, sz;

            int find(int x) {
                    if (parent[x] != x) parent[x] = find(parent[x]);
                            return parent[x];
                                }

                                public:
                                    vector<int> findRedundantConnection(vector<vector<int>>& edges) {
                                            int n = edges.size();
                                                    parent.resize(n + 1);
                                                            sz.assign(n + 1, 1);
                                                                    for (int i = 1; i <= n; i++) parent[i] = i;

                                                                            for (auto& e : edges) {
                                                                                        int a = find(e[0]), b = find(e[1]);
                                                                                                    if (a == b) return e;

                                                                                                                if (sz[a] < sz[b]) swap(a, b);
                                                                                                                            parent[b] = a;
                                                                                                                                        sz[a] += sz[b];
                                                                                                                                                }
                                                                                                                                                        return {};
                                                                                                                                                            }
                                                                                                                                                            };

