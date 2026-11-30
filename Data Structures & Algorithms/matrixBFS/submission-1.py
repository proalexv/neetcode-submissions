class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        # Step 1: Define the dimensions in a var
        ROWS, COLS = len(grid), len(grid[0])

        # Step 2: Define algo ds
        visited = set()
        queue = deque()

        # Step 3: Define return ans var
        length = 0
        # Step 3a: Add our start to the process
        queue.append((0,0))
        visited.add((0,0))

        # Step 4: define iterating while loop
        while queue: # while there's still nodes to process
            for i in range(len(queue)):
                r,c = queue.popleft()
                # Step 5: Base Case Checks
                if r == ROWS -1 and c == COLS -1:
                    return length # a valid path and the first to reach

                # Step 7: Base Check of neighbors
                neighbors = [[0,1], [0,-1], [1,0],[-1,0]]

                # step 6: Explore neighbors
                for dr, dc in neighbors:
                    if (min(r + dr, c + dc) < 0 or r + dr == ROWS or c + dc == COLS or
                        (r + dr, c + dc) in visited or grid[r + dr][c + dc] == 1):
                        continue
                    queue.append((r+dr, c+dc))
                    visited.add((r+dr, c+dc))

            length += 1

        return -1

