class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        '''adj = {i: [] for i in range(numCourses)}

        for  course, prereq in prerequisites:
            adj[prereq].append(course)
        
        state = [0] * numCourses

        def has_cycle(course):
            if state[course] == 1:
                return True
            if state[course] == 2:
                return False
            
            state[course] = 1

            for node in adj[course]:
                if has_cycle(node):
                    return True
            
            state[course] = 2
            return False


        for i in range(numCourses):

            if has_cycle(i):
                return False
        
        return True
        '''
        
        studied = 0
        cnt = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        ready = deque()

        for a, b in prerequisites:
            # b -> a
            adj[b].append(a)
            cnt[a] += 1

        for i in range(numCourses):
            if cnt[i] == 0:
                ready.append(i)

        while ready:
            course = ready.popleft()
            studied += 1

            for parent in adj[course]:
                cnt[parent] -= 1
                if cnt[parent] == 0:
                    ready.append(parent)

        return studied == numCourses
