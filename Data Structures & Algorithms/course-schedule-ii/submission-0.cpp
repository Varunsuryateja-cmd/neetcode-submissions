class Solution {
    public:
        vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
                vector<vector<int>> graph(numCourses);
                        vector<int> indegree(numCourses, 0);

                                for (auto& p : prerequisites) {
                                            graph[p[1]].push_back(p[0]);
                                                        indegree[p[0]]++;
                                                                }

                                                                        // order doubles as the BFS queue
                                                                                vector<int> order;
                                                                                        for (int i = 0; i < numCourses; i++) {
                                                                                                    if (indegree[i] == 0) order.push_back(i);
                                                                                                            }

                                                                                                                    for (int head = 0; head < order.size(); head++) {
                                                                                                                                for (int next : graph[order[head]]) {
                                                                                                                                                if (--indegree[next] == 0) order.push_back(next);
                                                                                                                                                            }
                                                                                                                                                                    }

                                                                                                                                                                            if (order.size() != numCourses) return {};
                                                                                                                                                                                    return order;
                                                                                                                                                                                        }
                                                                                                                                                                                        };
