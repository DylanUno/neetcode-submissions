class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 1. Build the adjacency list (list of lists) from prerequisites.
        adj = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            adj[prereq].append(course)

        # 2. Track states: 0 = unvisited, 1 = visiting (active stack), 2 = done
        state = [0] * numCourses

        def has_cycle(node: int) -> bool:
            state[node] = 1

            for nxt in adj[node]:
                # TODO: check state[nxt] for cycle (1), skip (2), or recurse (0)
                if state[nxt] == 1:
                    return True
                elif state[nxt] == 2:
                    continue
                elif state[nxt] == 0:
                    if has_cycle(nxt):
                        return True

            state[node] = 2
            return False

        # 3. Outer sweep so disconnected components and multiple entry points are checked.
        for course in range(numCourses):
            if state[course] == 0:
                # TODO: if a cycle exists starting from course, return False
                if has_cycle(course):
                    return False

        return True