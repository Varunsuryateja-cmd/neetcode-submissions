


class Solution:

  def canFinish(
      self, numCourses: int, prerequisites: List[List[int]]
  ) -> bool:
    prereq_map = defaultdict(list)
    for course, prereq in prerequisites:
      prereq_map[course].append(prereq)

    # 0 = unvisited, 1 = visiting (on current recursion path), 2 = verified safe
    state = [0] * numCourses

    def dfs(course: int) -> bool:
      if state[course] == 1:
        return False
      if state[course] == 2:
        return True

      state[course] = 1
      for pre in prereq_map[course]:
        if not dfs(pre):
          return False

      state[course] = 2
      return True

    for c in range(numCourses):
      if not dfs(c):
        return False

    return True