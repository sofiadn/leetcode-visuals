# Readable versions of the code templates on the pattern flashcards (same logic as
# cards.pdf, descriptive variable names). Keyed by card title.
PATTERN_CODE = {

"Hashing: seen before?": '''\
index_of = {}                      # or a set() if you only need "seen?"
for index, num in enumerate(nums):
    partner = target - num
    if partner in index_of:
        return [index_of[partner], index]
    index_of[num] = index''',

"Hashing: count & group": '''\
counts = defaultdict(int)          # or Counter(nums)
for num in nums:
    counts[num] += 1

groups = defaultdict(list)         # key -> items that share it
for word in words:
    key = "".join(sorted(word))
    groups[key].append(word)''',

"Prefix sums": '''\
prefix_sum, count = 0, 0
times_seen = {0: 1}                # prefix sum -> how often
for num in nums:
    prefix_sum += num
    count += times_seen.get(prefix_sum - k, 0)
    times_seen[prefix_sum] = times_seen.get(prefix_sum, 0) + 1
return count''',

"Two pointers: opposite ends": '''\
left, right = 0, len(nums) - 1
while left < right:
    total = nums[left] + nums[right]
    if total == target:
        record / return
        left += 1; right -= 1
    elif total < target:
        left += 1                  # need a bigger sum
    else:
        right -= 1                 # need a smaller sum''',

"Two pointers: read & write": '''\
write = 0                          # next spot for a kept item
for read in range(len(nums)):
    if keep(nums[read]):
        nums[write], nums[read] = nums[read], nums[write]
        write += 1''',

"Sliding window: grow & shrink": '''\
window = defaultdict(int)          # or set()
window_start = best = 0
for window_end in range(len(s)):
    add s[window_end] to window
    while window is not valid:
        remove s[window_start] from window
        window_start += 1
    best = max(best, window_end - window_start + 1)
return best''',

"Sliding window: fixed size k": '''\
window_sum = sum(nums[:k])
best = window_sum
for new_index in range(k, len(nums)):
    window_sum += nums[new_index] - nums[new_index - k]   # add new, drop oldest
    best = max(best, window_sum)
return best''',

"Binary search": '''\
low, high = 0, len(nums) - 1
while low <= high:
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
return low                         # insert position''',

"Binary search on the answer": '''\
low, high = smallest_possible, largest_possible
while low < high:
    guess = (low + high) // 2
    if is_enough(guess):
        high = guess               # works: try smaller
    else:
        low = guess + 1
return low''',

"Linked list basics": '''\
dummy = ListNode(0, head)          # avoids head edge cases

prev, current = None, head         # reverse a list
while current:
    next_node = current.next       # save
    current.next = prev            # flip
    prev, current = current, next_node   # move
return prev''',

"Fast & slow pointers": '''\
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True                # cycle
return False                       # (slow is now the middle)''',

"Stack: matching & simulation": '''\
open_brackets = []
opener_for = {')': '(', ']': '[', '}': '{'}
for char in s:
    if char in opener_for:
        if not open_brackets or open_brackets.pop() != opener_for[char]:
            return False
    else:
        open_brackets.append(char)
return not open_brackets''',

"Monotonic stack": '''\
answer = [0] * len(nums)
waiting = []                       # indexes, values decreasing
for index, num in enumerate(nums):
    while waiting and nums[waiting[-1]] < num:
        earlier = waiting.pop()
        answer[earlier] = index - earlier   # or num for the value
    waiting.append(index)
return answer''',

"Heap / top k": '''\
top_k = []                         # min-heap of the k largest
for num in nums:
    heapq.heappush(top_k, num)
    if len(top_k) > k:
        heapq.heappop(top_k)       # drop the smallest
return top_k[0]                    # kth largest''',

"Intervals": '''\
intervals.sort()
merged = [intervals[0]]
for start, end in intervals[1:]:
    last = merged[-1]
    if start <= last[1]:
        last[1] = max(last[1], end)    # overlap: stretch
    else:
        merged.append([start, end])
return merged''',

"Tree DFS (recursion)": '''\
def dfs(node):
    if not node:
        return 0
    left_result = dfs(node.left)
    right_result = dfs(node.right)
    # use left_result / right_result here, e.g. update best
    return 1 + max(left_result, right_result)''',

"Tree BFS (level order)": '''\
queue = deque([root]) if root else deque()
levels = []
while queue:
    level = []
    for _ in range(len(queue)):    # exactly this level's nodes
        node = queue.popleft()
        level.append(node.val)
        if node.left: queue.append(node.left)
        if node.right: queue.append(node.right)
    levels.append(level)''',

"Graph / grid BFS & DFS": '''\
def dfs(row, col):
    if (row < 0 or col < 0 or row >= rows or col >= cols
            or grid[row][col] != '1'):
        return
    grid[row][col] = '0'           # mark visited
    dfs(row + 1, col); dfs(row - 1, col)
    dfs(row, col + 1); dfs(row, col - 1)''',

"Topological sort": '''\
unlocks = defaultdict(list); waiting_on = [0] * n
for course, prereq in prereqs:     # prereq comes before course
    unlocks[prereq].append(course); waiting_on[course] += 1
ready = deque(c for c in range(n) if waiting_on[c] == 0)
order = []
while ready:
    course = ready.popleft(); order.append(course)
    for next_course in unlocks[course]:
        waiting_on[next_course] -= 1
        if waiting_on[next_course] == 0: ready.append(next_course)
return len(order) == n''',

"Backtracking": '''\
results, path = [], []
def backtrack(start):
    results.append(path[:])        # save a COPY
    for index in range(start, len(nums)):
        path.append(nums[index])   # choose
        backtrack(index + 1)       # explore (index to reuse)
        path.pop()                 # undo
backtrack(0)
return results''',

"1-D DP": '''\
# House Robber
best_two_back, best_one_back = 0, 0
for money in nums:
    best_two_back, best_one_back = best_one_back, max(best_one_back, best_two_back + money)
return best_one_back

# Coin Change: fewest[amount] = min(fewest[amount - coin] + 1)''',

"Running best (Kadane)": '''\
current = best = nums[0]
for num in nums[1:]:
    current = max(num, current + num)   # extend or restart
    best = max(best, current)
return best

# Stock: cheapest price so far, best = price - cheapest''',

"2-D DP": '''\
lcs = [[0] * (len_b + 1) for _ in range(len_a + 1)]
for i in range(1, len_a + 1):      # i chars of a, j chars of b
    for j in range(1, len_b + 1):
        if a[i - 1] == b[j - 1]:
            lcs[i][j] = lcs[i - 1][j - 1] + 1
        else:
            lcs[i][j] = max(lcs[i - 1][j], lcs[i][j - 1])
return lcs[len_a][len_b]''',

"Matrix manipulation": '''\
# Rotate 90 clockwise: transpose, then reverse rows
for row in range(size):
    for col in range(row + 1, size):
        matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
for row_values in matrix:
    row_values.reverse()

# Spiral: walls top/bottom/left/right,
# walk one side, then move that wall in''',

"Design classes": '''\
# OrderedDict = a dict that remembers order: front = oldest, back = newest
class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.cache = capacity, OrderedDict()
    def get(self, key):
        if key not in self.cache: return -1
        self.cache.move_to_end(key)        # most recently used
        return self.cache[key]
    def put(self, key, value):
        self.cache[key] = value
        self.cache.move_to_end(key)
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False) # evict the oldest''',

"String building": '''\
parts = []
for char in s:
    parts.append(transform(char))
return "".join(parts)              # O(n)

words = s.split()                  # handles extra spaces
return " ".join(reversed(words))''',

"Math & bit tricks": '''\
while number:                      # walk the digits
    last_digit = number % 10
    number //= 10

# XOR: a ^ a = 0, a ^ 0 = a  (Single Number)
# power of two: n > 0 and n & (n - 1) == 0
# fast pow: square x, halve n -> O(log n)
# add strings: from the end, keep a carry''',

"Greedy": '''\
farthest = 0                       # Jump Game
for index, jump in enumerate(nums):
    if index > farthest:
        return False               # can't reach this index
    farthest = max(farthest, index + jump)
return True''',
}
