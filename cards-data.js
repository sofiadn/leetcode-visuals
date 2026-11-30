window.CARDS = {
 "patterns": [
  {
   "category": "ARRAYS & HASHING",
   "title": "Hashing: seen before?",
   "use": "You need to know instantly whether a value (or its partner) has appeared.",
   "problems": "1 Two Sum, 217 Contains Duplicate, 219 Contains Duplicate II, 128 Longest Consecutive Sequence, 349 Intersection of Two Arrays, 202 Happy Number, 205 Isomorphic Strings, 383 Ransom Note, 387 First Unique Character, 645 Set Mismatch, 2965 Find Missing and Repeated Values",
   "color": "#2e6f95",
   "code": "seen = {}          # or set()\nfor i, x in enumerate(nums):\n    if target - x in seen:\n        return [seen[target - x], i]\n    seen[x] = i",
   "remember": "Use a set/dict for lookups: O(1). A list is O(n) per check and times out. Longest Consecutive: only count from starts (x-1 not in set)."
  },
  {
   "category": "ARRAYS & HASHING",
   "title": "Hashing: count & group",
   "use": "You need how many of each value, or to group items sharing a property.",
   "problems": "49 Group Anagrams, 242 Valid Anagram, 347 Top K Frequent Elements, 451 Sort Characters By Frequency, 249 Group Shifted Strings, 409 Longest Palindrome, 1331 Rank Transform of an Array, 169 Majority Element, 229 Majority Element II",
   "color": "#2e6f95",
   "code": "counts = defaultdict(int)   # or Counter(nums)\nfor x in nums:\n    counts[x] += 1\n\ngroups = defaultdict(list)\nfor w in words:\n    groups[\"\".join(sorted(w))].append(w)",
   "remember": "defaultdict removes the 'if key not in' check. Top K: count, then size-k heap or buckets (index = count)."
  },
  {
   "category": "ARRAYS & HASHING",
   "title": "Prefix sums",
   "use": "Sums (or counts) over contiguous subarrays / ranges, often 'how many subarrays equal k'.",
   "problems": "560 Subarray Sum Equals K, 525 Contiguous Array, 523 Continuous Subarray Sum, 974 Subarray Sums Divisible by K, 1248 Count Number of Nice Subarrays, 1524 Number of Sub-arrays With Odd Sum, 303 Range Sum Query, 304 Range Sum Query 2D, 238 Product of Array Except Self, 1480 Running Sum, 1109 Corporate Flight Bookings",
   "color": "#2e6f95",
   "code": "prefix, count = 0, 0\nseen = {0: 1}          # prefix value -> times seen\nfor x in nums:\n    prefix += x\n    count += seen.get(prefix - k, 0)\n    seen[prefix] = seen.get(prefix, 0) + 1\nreturn count",
   "remember": "Range sum i..j = pre[j+1] - pre[i] (pre starts with 0). Contiguous Array: treat 0 as -1, store FIRST index of each sum."
  },
  {
   "category": "TWO POINTERS",
   "title": "Two pointers: opposite ends",
   "use": "Sorted input, pairs that hit a target, or comparing both ends and moving inward.",
   "problems": "125 Valid Palindrome, 167 Two Sum II, 15 3Sum, 16 3Sum Closest, 11 Container With Most Water, 42 Trapping Rain Water, 977 Squares of a Sorted Array, 344 Reverse String, 345 Reverse Vowels, 881 Boats to Save People, 633 Sum of Square Numbers",
   "color": "#7a4e9e",
   "code": "left, right = 0, len(nums) - 1\nwhile left < right:\n    s = nums[left] + nums[right]\n    if s == target:\n        record / return\n        left += 1; right -= 1\n    elif s < target:\n        left += 1\n    else:\n        right -= 1",
   "remember": "3Sum: sort, fix i, two pointers, skip duplicates. Container: move the shorter wall."
  },
  {
   "category": "TWO POINTERS",
   "title": "Two pointers: read & write",
   "use": "Rearrange / filter in place, or walk two sequences side by side.",
   "problems": "26 Remove Duplicates from Sorted Array, 27 Remove Element, 80 Remove Duplicates II, 283 Move Zeroes, 75 Sort Colors, 88 Merge Sorted Array, 2149 Rearrange Array Elements by Sign, 392 Is Subsequence, 1768 Merge Strings Alternately, 986 Interval List Intersections",
   "color": "#7a4e9e",
   "code": "write = 0\nfor read in range(len(nums)):\n    if keep(nums[read]):\n        nums[write], nums[read] = \\\n            nums[read], nums[write]\n        write += 1",
   "remember": "Merge Sorted Array: fill from the BACK. Sort Colors: write_0 front, write_2 back, don't move read after a back swap."
  },
  {
   "category": "SLIDING WINDOW",
   "title": "Sliding window: grow & shrink",
   "use": "Longest / shortest CONTIGUOUS substring or subarray where a condition holds.",
   "problems": "3 Longest Substring Without Repeating Characters, 424 Longest Repeating Character Replacement, 76 Minimum Window Substring, 209 Minimum Size Subarray Sum, 904 Fruit Into Baskets, 1004 Max Consecutive Ones III, 713 Subarray Product Less Than K, 1358 Substrings Containing All Three Characters, 1838 Frequency of the Most Frequent Element, 3090 Max Length Substring With Two Occurrences",
   "color": "#2f8a5b",
   "code": "window = defaultdict(int)   # or set()\nleft = best = 0\nfor right in range(len(s)):\n    add s[right] to window\n    while window not valid:\n        remove s[left]\n        left += 1\n    best = max(best, right - left + 1)\nreturn best",
   "remember": "Only 2 things change: what you track and what 'valid' means. Shortest window: record INSIDE the while."
  },
  {
   "category": "SLIDING WINDOW",
   "title": "Sliding window: fixed size k",
   "use": "Every window of exactly k items (average, count, max, anagram check).",
   "problems": "643 Maximum Average Subarray I, 1456 Maximum Number of Vowels in a Substring, 567 Permutation in String, 239 Sliding Window Maximum, 219 Contains Duplicate II",
   "color": "#2f8a5b",
   "code": "window = sum(nums[:k])\nbest = window\nfor i in range(k, len(nums)):\n    window += nums[i] - nums[i - k]\n    best = max(best, window)\nreturn best",
   "remember": "Add the new item, remove the one that fell out (i - k). Sliding Window Max: monotonic decreasing deque of indices."
  },
  {
   "category": "BINARY SEARCH",
   "title": "Binary search",
   "use": "Sorted (or rotated sorted) data, or 'find in O(log n)'.",
   "problems": "704 Binary Search, 35 Search Insert Position, 278 First Bad Version, 69 Sqrt(x), 367 Valid Perfect Square, 441 Arranging Coins, 34 First and Last Position, 74 Search a 2D Matrix, 33 Search in Rotated Sorted Array, 162 Find Peak Element, 540 Single Element in a Sorted Array, 658 Find K Closest Elements, 4 Median of Two Sorted Arrays",
   "color": "#b5651d",
   "code": "lo, hi = 0, len(nums) - 1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if nums[mid] == target:\n        return mid\n    if nums[mid] < target:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nreturn lo        # insert position",
   "remember": "After the loop, lo = first index >= target. Rotated array: one half is always sorted - check if target is in it."
  },
  {
   "category": "BINARY SEARCH",
   "title": "Binary search on the answer",
   "use": "'Minimum speed / capacity / days so that...' - the answer is a number in a range and 'is X enough?' is yes/no.",
   "problems": "875 Koko Eating Bananas, 1011 Capacity To Ship Packages Within D Days, 1283 Find the Smallest Divisor Given a Threshold, 1482 Minimum Number of Days to Make m Bouquets, 410 Split Array Largest Sum",
   "color": "#b5651d",
   "code": "lo, hi = smallest_possible, largest_possible\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    if enough(mid):\n        hi = mid         # mid works, try smaller\n    else:\n        lo = mid + 1\nreturn lo",
   "remember": "Write enough(x) first (a simple O(n) check). Ceil division: (a + b - 1) // b."
  },
  {
   "category": "LINKED LIST",
   "title": "Linked list basics",
   "use": "Reverse, merge, remove or rearrange nodes.",
   "problems": "206 Reverse Linked List, 21 Merge Two Sorted Lists, 2 Add Two Numbers, 19 Remove Nth Node From End, 143 Reorder List, 24 Swap Nodes in Pairs, 25 Reverse Nodes in k-Group, 83 Remove Duplicates from Sorted List, 203 Remove Linked List Elements, 160 Intersection of Two Linked Lists, 148 Sort List, 237 Delete Node in a Linked List",
   "color": "#a23b5a",
   "code": "dummy = ListNode(0, head)   # avoids head edge cases\n\nprev, curr = None, head     # reverse\nwhile curr:\n    nxt = curr.next         # save\n    curr.next = prev        # flip\n    prev, curr = curr, nxt  # move\nreturn prev",
   "remember": "Reorder / Palindrome list: find middle, reverse second half, then merge or compare. Nth from end: fast pointer n+1 ahead."
  },
  {
   "category": "LINKED LIST",
   "title": "Fast & slow pointers",
   "use": "Cycle detection, finding the middle, or a hidden cycle in index -> value.",
   "problems": "141 Linked List Cycle, 142 Linked List Cycle II, 876 Middle of the Linked List, 234 Palindrome Linked List, 202 Happy Number, 287 Find the Duplicate Number",
   "color": "#a23b5a",
   "code": "slow = fast = head\nwhile fast and fast.next:\n    slow = slow.next\n    fast = fast.next.next\n    if slow is fast:\n        return True       # cycle\nreturn False              # slow = middle",
   "remember": "Cycle start (142): after meeting, move one pointer to head; step both by 1 until they meet."
  },
  {
   "category": "STACK",
   "title": "Stack: matching & simulation",
   "use": "Brackets, nested structures, undo-style 'most recent first', expression evaluation.",
   "problems": "20 Valid Parentheses, 1249 Minimum Remove to Make Valid Parentheses, 921 Minimum Add to Make Parentheses Valid, 32 Longest Valid Parentheses, 1614 Maximum Nesting Depth, 856 Score of Parentheses, 150 Evaluate Reverse Polish Notation, 227 Basic Calculator II, 394 Decode String, 71 Simplify Path, 682 Baseball Game, 735 Asteroid Collision, 155 Min Stack",
   "color": "#4a5d23",
   "code": "stack = []\npairs = {')': '(', ']': '[', '}': '{'}\nfor ch in s:\n    if ch in pairs:\n        if not stack or stack.pop() != pairs[ch]:\n            return False\n    else:\n        stack.append(ch)\nreturn not stack",
   "remember": "Only one bracket type? A counter is enough. 1249: push indices of '(' and remove unmatched ones."
  },
  {
   "category": "STACK",
   "title": "Monotonic stack",
   "use": "'Next greater / next warmer / previous smaller' element for every position.",
   "problems": "496 Next Greater Element I, 503 Next Greater Element II, 739 Daily Temperatures, 901 Online Stock Span, 1762 Buildings With an Ocean View, 42 Trapping Rain Water",
   "color": "#4a5d23",
   "code": "res = [0] * len(nums)\nstack = []          # indices, values decreasing\nfor i, x in enumerate(nums):\n    while stack and nums[stack[-1]] < x:\n        j = stack.pop()\n        res[j] = i - j      # or x for the value\n    stack.append(i)\nreturn res",
   "remember": "Each index is pushed and popped once -> O(n). Circular array (503): loop 2n times using i % n."
  },
  {
   "category": "HEAP",
   "title": "Heap / top k",
   "use": "k largest / smallest / most frequent, merging sorted lists, running median.",
   "problems": "215 Kth Largest Element, 347 Top K Frequent Elements, 23 Merge k Sorted Lists, 295 Find Median from Data Stream, 621 Task Scheduler, 658 Find K Closest Elements",
   "color": "#8b3a3a",
   "code": "heap = []\nfor x in nums:\n    heapq.heappush(heap, x)\n    if len(heap) > k:\n        heapq.heappop(heap)   # drop smallest\nreturn heap[0]                # kth largest",
   "remember": "Min-heap only: push -x for a max-heap. Tuples sort by first item: (priority, value). Median: max-heap low half + min-heap high half."
  },
  {
   "category": "INTERVALS",
   "title": "Intervals",
   "use": "Ranges with start and end: merge, overlap, intersect, rooms.",
   "problems": "56 Merge Intervals, 435 Non-overlapping Intervals, 986 Interval List Intersections",
   "color": "#3b6e8f",
   "code": "intervals.sort()\nmerged = [intervals[0]]\nfor start, end in intervals[1:]:\n    if start <= merged[-1][1]:\n        merged[-1][1] = max(merged[-1][1], end)\n    else:\n        merged.append([start, end])\nreturn merged",
   "remember": "435: sort by END, greedily keep the earliest finisher. Meeting rooms: min-heap of end times."
  },
  {
   "category": "TREES",
   "title": "Tree DFS (recursion)",
   "use": "Depth, paths, comparing trees, validating, anything solved from children up.",
   "problems": "226 Invert Binary Tree, 100 Same Tree, 101 Symmetric Tree, 110 Balanced Binary Tree, 543 Diameter of Binary Tree, 98 Validate BST, 129 Sum Root to Leaf Numbers, 108 Sorted Array to BST, 222 Count Complete Tree Nodes, 94 Inorder Traversal, 144 Preorder Traversal, 297 Serialize and Deserialize, 339 Nested List Weight Sum",
   "color": "#2e7d32",
   "code": "def dfs(node):\n    if not node:\n        return 0\n    left = dfs(node.left)\n    right = dfs(node.right)\n    # use left/right here, e.g. update best\n    return 1 + max(left, right)",
   "remember": "Base case is None, not a leaf. Return one thing up, track another on the side (Diameter). BST: pass (low, high) bounds down."
  },
  {
   "category": "TREES",
   "title": "Tree BFS (level order)",
   "use": "Anything per level: level lists, right side view, zigzag, columns.",
   "problems": "102 Level Order Traversal, 103 Zigzag Level Order, 199 Right Side View, 987 Vertical Order Traversal",
   "color": "#2e7d32",
   "code": "q = deque([root]) if root else deque()\nres = []\nwhile q:\n    level = []\n    for _ in range(len(q)):\n        node = q.popleft()\n        level.append(node.val)\n        if node.left: q.append(node.left)\n        if node.right: q.append(node.right)\n    res.append(level)",
   "remember": "len(q) at the start of the loop = size of this level. Right side view: last item of each level."
  },
  {
   "category": "GRAPHS",
   "title": "Graph / grid BFS & DFS",
   "use": "Islands, regions, connectivity, shortest path in an unweighted grid or graph.",
   "problems": "200 Number of Islands, 994 Rotting Oranges, 1091 Shortest Path in Binary Matrix, 130 Surrounded Regions, 547 Number of Provinces, 787 Cheapest Flights Within K Stops",
   "color": "#1f5f8b",
   "code": "def dfs(r, c):\n    if (r < 0 or c < 0 or r >= R or c >= C\n            or grid[r][c] != '1'):\n        return\n    grid[r][c] = '0'          # mark visited\n    for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):\n        dfs(r + dr, c + dc)",
   "remember": "Shortest path / minutes -> BFS by levels (multi-source for Rotting Oranges). Always keep a visited set. Connectivity: union-find works too."
  },
  {
   "category": "GRAPHS",
   "title": "Topological sort",
   "use": "Prerequisites / ordering with dependencies, or detecting a cycle in a directed graph.",
   "problems": "207 Course Schedule, 210 Course Schedule II",
   "color": "#1f5f8b",
   "code": "graph = defaultdict(list); indeg = [0] * n\nfor a, b in prereqs:          # b before a\n    graph[b].append(a); indeg[a] += 1\nq = deque(i for i in range(n) if indeg[i] == 0)\norder = []\nwhile q:\n    node = q.popleft(); order.append(node)\n    for nxt in graph[node]:\n        indeg[nxt] -= 1\n        if indeg[nxt] == 0: q.append(nxt)\nreturn len(order) == n",
   "remember": "If not every node gets processed, there's a cycle. 210 returns 'order'."
  },
  {
   "category": "BACKTRACKING",
   "title": "Backtracking",
   "use": "Generate ALL subsets, permutations, combinations or valid arrangements.",
   "problems": "78 Subsets, 90 Subsets II, 46 Permutations, 77 Combinations, 39 Combination Sum, 17 Letter Combinations of a Phone Number, 22 Generate Parentheses, 131 Palindrome Partitioning, 51 N-Queens, 301 Remove Invalid Parentheses",
   "color": "#6a3d9a",
   "code": "res, path = [], []\ndef backtrack(start):\n    res.append(path[:])        # save a COPY\n    for i in range(start, len(nums)):\n        path.append(nums[i])   # choose\n        backtrack(i + 1)       # explore (i to reuse)\n        path.pop()             # undo\nbacktrack(0)\nreturn res",
   "remember": "Duplicates (Subsets II): sort, skip if i > start and nums[i] == nums[i-1]. Permutations: track a used set."
  },
  {
   "category": "DYNAMIC PROGRAMMING",
   "title": "1-D DP",
   "use": "Count ways / best value where each answer builds on smaller ones.",
   "problems": "70 Climbing Stairs, 509 Fibonacci Number, 198 House Robber, 213 House Robber II, 322 Coin Change, 300 Longest Increasing Subsequence, 91 Decode Ways, 279 Perfect Squares, 343 Integer Break, 413 Arithmetic Slices",
   "color": "#c0392b",
   "code": "# House Robber\nprev2, prev1 = 0, 0\nfor x in nums:\n    prev2, prev1 = prev1, max(prev1, prev2 + x)\nreturn prev1\n\n# Coin Change: dp[a] = min(dp[a - c] + 1)",
   "remember": "Say dp[i] in words first. Then: base cases, the formula, the order to fill. Only need the last 2? Use 2 variables."
  },
  {
   "category": "DYNAMIC PROGRAMMING",
   "title": "Running best (Kadane)",
   "use": "Best subarray / best buy-sell / keep a running min or max as you scan.",
   "problems": "53 Maximum Subarray, 152 Maximum Product Subarray, 121 Best Time to Buy and Sell Stock, 122 Best Time to Buy and Sell Stock II, 1732 Find the Highest Altitude",
   "color": "#c0392b",
   "code": "cur = best = nums[0]\nfor x in nums[1:]:\n    cur = max(x, cur + x)    # extend or restart\n    best = max(best, cur)\nreturn best\n\n# Stock: min_price so far, best = price - min",
   "remember": "Max Product: track cur max AND cur min (a negative flips them)."
  },
  {
   "category": "DYNAMIC PROGRAMMING",
   "title": "2-D DP",
   "use": "Two strings, a grid, or (start, end) ranges.",
   "problems": "62 Unique Paths, 63 Unique Paths II, 120 Triangle, 1143 Longest Common Subsequence, 72 Edit Distance, 5 Longest Palindromic Substring, 115 Distinct Subsequences, 10 Regular Expression Matching, 44 Wildcard Matching, 494 Target Sum, 486 Predict the Winner, 877 Stone Game, 312 Burst Balloons",
   "color": "#c0392b",
   "code": "dp = [[0] * (n + 1) for _ in range(m + 1)]\nfor i in range(1, m + 1):\n    for j in range(1, n + 1):\n        if a[i-1] == b[j-1]:\n            dp[i][j] = dp[i-1][j-1] + 1\n        else:\n            dp[i][j] = max(dp[i-1][j], dp[i][j-1])\nreturn dp[m][n]",
   "remember": "Extra row/col of 0s handles empty prefixes. Edit Distance: 1 + min(insert, delete, replace). Palindromic substring: expand around centers."
  },
  {
   "category": "MATRIX",
   "title": "Matrix manipulation",
   "use": "Rotate, spiral, mark rows/columns, validate a grid.",
   "problems": "48 Rotate Image, 54 Spiral Matrix, 73 Set Matrix Zeroes, 36 Valid Sudoku, 240 Search a 2D Matrix II",
   "color": "#5d6d7e",
   "code": "# Rotate 90 clockwise: transpose, reverse rows\nfor i in range(n):\n    for j in range(i + 1, n):\n        m[i][j], m[j][i] = m[j][i], m[i][j]\nfor row in m:\n    row.reverse()\n\n# Spiral: walls top/bottom/left/right,\n# walk one side, then move that wall in",
   "remember": "Sudoku box index = (r // 3) * 3 + c // 3. 240: start top-right, go left if too big, down if too small."
  },
  {
   "category": "DESIGN",
   "title": "Design classes",
   "use": "Implement a data structure with O(1) or O(log n) operations.",
   "problems": "146 LRU Cache, 155 Min Stack, 208 Implement Trie, 295 Find Median from Data Stream, 297 Serialize and Deserialize Binary Tree",
   "color": "#7d5a2e",
   "code": "class LRUCache:\n    def __init__(self, cap):\n        self.cap, self.d = cap, OrderedDict()\n    def get(self, k):\n        if k not in self.d: return -1\n        self.d.move_to_end(k)\n        return self.d[k]\n    def put(self, k, v):\n        self.d[k] = v\n        self.d.move_to_end(k)\n        if len(self.d) > self.cap:\n            self.d.popitem(last=False)",
   "remember": "Interviewers may ask for hashmap + doubly linked list instead. Min Stack: push (val, min so far)."
  },
  {
   "category": "STRINGS",
   "title": "String building",
   "use": "Parse, reverse, compare or build strings.",
   "problems": "14 Longest Common Prefix, 28 Index of First Occurrence, 58 Length of Last Word, 151 Reverse Words in a String, 6 Zigzag Conversion, 38 Count and Say, 8 String to Integer (atoi), 408 Valid Word Abbreviation, 796 Rotate String, 1071 GCD of Strings, 824 Goat Latin",
   "color": "#16697a",
   "code": "parts = []\nfor ch in s:\n    parts.append(transform(ch))\nreturn \"\".join(parts)       # O(n)\n\nwords = s.split()           # handles extra spaces\nreturn \" \".join(reversed(words))",
   "remember": "Strings are immutable: build a list and join; += in a loop can be O(n^2). Rotate String: goal in s + s."
  },
  {
   "category": "MATH & BITS",
   "title": "Math & bit tricks",
   "use": "Digits, number conversions, powers, XOR puzzles.",
   "problems": "7 Reverse Integer, 9 Palindrome Number, 13 Roman to Integer, 12 Integer to Roman, 50 Pow(x, n), 66 Plus One, 67 Add Binary, 415 Add Strings, 136 Single Number, 137 Single Number II, 231 Power of Two, 268 Missing Number, 258 Add Digits, 204 Count Primes",
   "color": "#6c3483",
   "code": "while x:                    # digits\n    digit = x % 10\n    x //= 10\n\n# XOR: a ^ a = 0, a ^ 0 = a  (Single Number)\n# power of two: n > 0 and n & (n - 1) == 0\n# fast pow: square x, halve n -> O(log n)\n# add strings: from the end, keep a carry",
   "remember": "Missing Number: n*(n+1)//2 - sum(nums). Count Primes: sieve of Eratosthenes."
  },
  {
   "category": "GREEDY",
   "title": "Greedy",
   "use": "A locally best choice at each step leads to the best overall answer.",
   "problems": "55 Jump Game, 605 Can Place Flowers, 135 Candy, 621 Task Scheduler, 881 Boats to Save People, 179 Largest Number, 31 Next Permutation, 435 Non-overlapping Intervals, 122 Best Time to Buy and Sell Stock II",
   "color": "#9a7d0a",
   "code": "farthest = 0                 # Jump Game\nfor i, jump in enumerate(nums):\n    if i > farthest:\n        return False\n    farthest = max(farthest, i + jump)\nreturn True",
   "remember": "Often sort first. Candy: one pass left-to-right, one right-to-left. Largest Number: sort with key comparing a+b vs b+a."
  }
 ],
 "problems": [
  {
   "num": 1,
   "difficulty": "EASY",
   "title": "Two Sum",
   "pattern": "Hashing",
   "idea": "Map value -> index. For each x, check if target - x is already in the map before adding x.",
   "complexity": "O(n) time, O(n) space"
  },
  {
   "num": 2,
   "difficulty": "MEDIUM",
   "title": "Add Two Numbers",
   "pattern": "Linked list",
   "idea": "Walk both lists with a carry; dummy head; keep going while l1, l2 or carry.",
   "complexity": "O(max(m, n))"
  },
  {
   "num": 3,
   "difficulty": "MEDIUM",
   "title": "Longest Substring Without Repeating Characters",
   "pattern": "Sliding window",
   "idea": "Set of chars in window. While s[right] is in it, remove s[left] and move left. Track max length.",
   "complexity": "O(n)"
  },
  {
   "num": 4,
   "difficulty": "HARD",
   "title": "Median of Two Sorted Arrays",
   "pattern": "Binary search",
   "idea": "Binary search how many to take from the smaller array; check the 4 cards around the cut.",
   "complexity": "O(log min(m, n))"
  },
  {
   "num": 5,
   "difficulty": "MEDIUM",
   "title": "Longest Palindromic Substring",
   "pattern": "Expand around center",
   "idea": "For each index, expand for odd (i, i) and even (i, i+1) centers; keep the longest.",
   "complexity": "O(n^2) time, O(1) space"
  },
  {
   "num": 7,
   "difficulty": "MEDIUM",
   "title": "Reverse Integer",
   "pattern": "Math",
   "idea": "Pop digits with % 10 and // 10 on abs(x), rebuild, restore sign; return 0 if outside 32-bit range.",
   "complexity": "O(log x)"
  },
  {
   "num": 9,
   "difficulty": "EASY",
   "title": "Palindrome Number",
   "pattern": "Math",
   "idea": "Negatives are False. Reverse the digits (or half of them) and compare.",
   "complexity": "O(log x)"
  },
  {
   "num": 11,
   "difficulty": "MEDIUM",
   "title": "Container With Most Water",
   "pattern": "Two pointers",
   "idea": "Pointers at both ends. Area = min(h) * width. Move the SHORTER wall inward.",
   "complexity": "O(n) time, O(1) space"
  },
  {
   "num": 13,
   "difficulty": "EASY",
   "title": "Roman to Integer",
   "pattern": "Hashing / scan",
   "idea": "Map symbols to values. If a value is smaller than the next one, subtract it; otherwise add.",
   "complexity": "O(n)"
  },
  {
   "num": 14,
   "difficulty": "EASY",
   "title": "Longest Common Prefix",
   "pattern": "Strings",
   "idea": "Compare column by column across all strings; stop at first mismatch (or sort and compare first & last).",
   "complexity": "O(total chars)"
  },
  {
   "num": 15,
   "difficulty": "MEDIUM",
   "title": "3Sum",
   "pattern": "Sort + two pointers",
   "idea": "Sort. Fix i (skip duplicate values), two pointers for -nums[i]; after a match skip duplicate lefts.",
   "complexity": "O(n^2)"
  },
  {
   "num": 16,
   "difficulty": "MEDIUM",
   "title": "3Sum Closest",
   "pattern": "Sort + two pointers",
   "idea": "Same as 3Sum, but track the sum with the smallest abs(sum - target).",
   "complexity": "O(n^2)"
  },
  {
   "num": 17,
   "difficulty": "MEDIUM",
   "title": "Letter Combinations of a Phone Number",
   "pattern": "Backtracking",
   "idea": "Map digit -> letters. Backtrack digit by digit, trying each letter; save when path length == len(digits).",
   "complexity": "O(4^n * n)"
  },
  {
   "num": 19,
   "difficulty": "MEDIUM",
   "title": "Remove Nth Node From End of List",
   "pattern": "Linked list / two pointers",
   "idea": "Dummy node. Move fast n+1 ahead, then move both until fast is None; slow.next = slow.next.next.",
   "complexity": "O(n), one pass"
  },
  {
   "num": 20,
   "difficulty": "EASY",
   "title": "Valid Parentheses",
   "pattern": "Stack",
   "idea": "Push opens. On a close, the top must be its matching open. Stack must be empty at the end.",
   "complexity": "O(n)"
  },
  {
   "num": 21,
   "difficulty": "EASY",
   "title": "Merge Two Sorted Lists",
   "pattern": "Linked list",
   "idea": "Dummy + tail. Attach the smaller node, move tail; finally tail.next = l1 or l2.",
   "complexity": "O(m + n), O(1) space"
  },
  {
   "num": 22,
   "difficulty": "MEDIUM",
   "title": "Generate Parentheses",
   "pattern": "Backtracking",
   "idea": "Add '(' if open < n; add ')' if close < open. Save when length == 2n.",
   "complexity": "O(Catalan number)"
  },
  {
   "num": 23,
   "difficulty": "HARD",
   "title": "Merge k Sorted Lists",
   "pattern": "Heap",
   "idea": "Min-heap of (val, i, node) for each list head. Pop smallest, attach it, push its next.",
   "complexity": "O(N log k)"
  },
  {
   "num": 26,
   "difficulty": "EASY",
   "title": "Remove Duplicates from Sorted Array",
   "pattern": "Two pointers (read/write)",
   "idea": "Write pointer starts at 1; copy nums[read] when it differs from nums[write - 1]. Return write.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 31,
   "difficulty": "MEDIUM",
   "title": "Next Permutation",
   "pattern": "Array / greedy",
   "idea": "From the right, find first i with nums[i] < nums[i+1]. Swap with the rightmost bigger value; reverse everything after i.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 33,
   "difficulty": "MEDIUM",
   "title": "Search in Rotated Sorted Array",
   "pattern": "Binary search",
   "idea": "One half around mid is always sorted. If target is inside the sorted half, go there; else go to the other half.",
   "complexity": "O(log n)"
  },
  {
   "num": 34,
   "difficulty": "MEDIUM",
   "title": "Find First and Last Position of Element",
   "pattern": "Binary search",
   "idea": "Two binary searches: one keeps going left on a match (first), one keeps going right (last).",
   "complexity": "O(log n)"
  },
  {
   "num": 39,
   "difficulty": "MEDIUM",
   "title": "Combination Sum",
   "pattern": "Backtracking",
   "idea": "Backtrack with a start index; recurse with i (not i + 1) so a number can be reused; stop when sum > target.",
   "complexity": "Exponential"
  },
  {
   "num": 42,
   "difficulty": "HARD",
   "title": "Trapping Rain Water",
   "pattern": "Prefix max / two pointers",
   "idea": "Water at i = min(maxLeft, maxRight) - h[i]. Two pointers: move the side with the smaller max.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 46,
   "difficulty": "MEDIUM",
   "title": "Permutations",
   "pattern": "Backtracking",
   "idea": "Backtrack, choosing any unused number each step (used set); save when path has n numbers.",
   "complexity": "O(n * n!)"
  },
  {
   "num": 48,
   "difficulty": "MEDIUM",
   "title": "Rotate Image",
   "pattern": "Matrix",
   "idea": "Transpose (swap m[i][j] with m[j][i]), then reverse each row.",
   "complexity": "O(n^2), O(1) space"
  },
  {
   "num": 49,
   "difficulty": "MEDIUM",
   "title": "Group Anagrams",
   "pattern": "Hashing (group)",
   "idea": "Key = ''.join(sorted(word)) (or a 26-count tuple). defaultdict(list), append word under its key.",
   "complexity": "O(n * k log k)"
  },
  {
   "num": 50,
   "difficulty": "MEDIUM",
   "title": "Pow(x, n)",
   "pattern": "Math (fast power)",
   "idea": "If n < 0: x = 1/x, n = -n. While n: if n odd multiply result by x; x *= x; n //= 2.",
   "complexity": "O(log n)"
  },
  {
   "num": 53,
   "difficulty": "MEDIUM",
   "title": "Maximum Subarray",
   "pattern": "Kadane",
   "idea": "cur = max(x, cur + x) - extend or restart; best = max(best, cur).",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 54,
   "difficulty": "MEDIUM",
   "title": "Spiral Matrix",
   "pattern": "Matrix",
   "idea": "Keep top, bottom, left, right walls. Walk one edge, move that wall in; stop when walls cross.",
   "complexity": "O(m * n)"
  },
  {
   "num": 55,
   "difficulty": "MEDIUM",
   "title": "Jump Game",
   "pattern": "Greedy",
   "idea": "Track farthest reachable index. If i > farthest, return False.",
   "complexity": "O(n)"
  },
  {
   "num": 56,
   "difficulty": "MEDIUM",
   "title": "Merge Intervals",
   "pattern": "Intervals",
   "idea": "Sort by start. If start <= last merged end, extend end with max; else append.",
   "complexity": "O(n log n)"
  },
  {
   "num": 62,
   "difficulty": "MEDIUM",
   "title": "Unique Paths",
   "pattern": "2-D DP",
   "idea": "dp[r][c] = dp[r-1][c] + dp[r][c-1]; first row and column are 1. One row array is enough.",
   "complexity": "O(m * n)"
  },
  {
   "num": 70,
   "difficulty": "EASY",
   "title": "Climbing Stairs",
   "pattern": "1-D DP",
   "idea": "ways(n) = ways(n-1) + ways(n-2). Two variables starting at 1, 1.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 71,
   "difficulty": "MEDIUM",
   "title": "Simplify Path",
   "pattern": "Stack",
   "idea": "Split on '/'; skip '' and '.'; '..' pops; otherwise push. Return '/' + '/'.join(stack).",
   "complexity": "O(n)"
  },
  {
   "num": 72,
   "difficulty": "MEDIUM",
   "title": "Edit Distance",
   "pattern": "2-D DP",
   "idea": "If chars match dp[i-1][j-1], else 1 + min(insert, delete, replace). Row 0 / col 0 = i or j.",
   "complexity": "O(m * n)"
  },
  {
   "num": 73,
   "difficulty": "MEDIUM",
   "title": "Set Matrix Zeroes",
   "pattern": "Matrix",
   "idea": "Record which rows and cols have a 0 (sets), then zero them. O(1) space: use first row/col as markers.",
   "complexity": "O(m * n)"
  },
  {
   "num": 76,
   "difficulty": "HARD",
   "title": "Minimum Window Substring",
   "pattern": "Sliding window",
   "idea": "Count needed chars. Grow right until all are covered; then shrink left while still covered, recording the min window.",
   "complexity": "O(m + n)"
  },
  {
   "num": 78,
   "difficulty": "MEDIUM",
   "title": "Subsets",
   "pattern": "Backtracking",
   "idea": "At each index choose include or skip. Save a COPY of path at the end (or at every call).",
   "complexity": "O(n * 2^n)"
  },
  {
   "num": 88,
   "difficulty": "EASY",
   "title": "Merge Sorted Array",
   "pattern": "Two pointers",
   "idea": "Fill nums1 from the BACK with the larger of the two tails.",
   "complexity": "O(m + n), O(1) space"
  },
  {
   "num": 98,
   "difficulty": "MEDIUM",
   "title": "Validate Binary Search Tree",
   "pattern": "Tree DFS",
   "idea": "Pass (low, high) bounds down: left gets (low, node.val), right gets (node.val, high). Or inorder must be strictly increasing.",
   "complexity": "O(n)"
  },
  {
   "num": 102,
   "difficulty": "MEDIUM",
   "title": "Binary Tree Level Order Traversal",
   "pattern": "Tree BFS",
   "idea": "Queue. Each round, pop len(queue) nodes = one level; add their children.",
   "complexity": "O(n)"
  },
  {
   "num": 121,
   "difficulty": "EASY",
   "title": "Best Time to Buy and Sell Stock",
   "pattern": "Running min",
   "idea": "Track the lowest price so far; best = max(best, price - lowest).",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 122,
   "difficulty": "MEDIUM",
   "title": "Best Time to Buy and Sell Stock II",
   "pattern": "Greedy",
   "idea": "Add every positive day-to-day increase.",
   "complexity": "O(n)"
  },
  {
   "num": 125,
   "difficulty": "EASY",
   "title": "Valid Palindrome",
   "pattern": "Two pointers",
   "idea": "Pointers at both ends; skip non-alphanumeric; compare lowercase.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 128,
   "difficulty": "MEDIUM",
   "title": "Longest Consecutive Sequence",
   "pattern": "Hash set",
   "idea": "Put all in a set. Only start counting from x where x - 1 is NOT in the set; count up while x + 1 exists.",
   "complexity": "O(n)"
  },
  {
   "num": 129,
   "difficulty": "MEDIUM",
   "title": "Sum Root to Leaf Numbers",
   "pattern": "Tree DFS",
   "idea": "Pass cur * 10 + node.val down; add it to the total at leaves.",
   "complexity": "O(n)"
  },
  {
   "num": 131,
   "difficulty": "MEDIUM",
   "title": "Palindrome Partitioning",
   "pattern": "Backtracking",
   "idea": "From start, try every prefix that is a palindrome; recurse on the rest; undo.",
   "complexity": "O(n * 2^n)"
  },
  {
   "num": 136,
   "difficulty": "EASY",
   "title": "Single Number",
   "pattern": "Bit manipulation",
   "idea": "XOR everything: pairs cancel (a ^ a = 0), the single one remains.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 141,
   "difficulty": "EASY",
   "title": "Linked List Cycle",
   "pattern": "Fast & slow pointers",
   "idea": "Slow moves 1, fast moves 2. If they meet, there's a cycle; if fast hits None, there isn't.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 143,
   "difficulty": "MEDIUM",
   "title": "Reorder List",
   "pattern": "Linked list",
   "idea": "Find middle (fast/slow), reverse second half, merge the two halves alternately.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 146,
   "difficulty": "MEDIUM",
   "title": "LRU Cache",
   "pattern": "Design",
   "idea": "Hashmap + doubly linked list (most recent at one end), or OrderedDict with move_to_end / popitem(last=False).",
   "complexity": "O(1) per operation"
  },
  {
   "num": 150,
   "difficulty": "MEDIUM",
   "title": "Evaluate Reverse Polish Notation",
   "pattern": "Stack",
   "idea": "Push numbers. On an operator pop b then a, push a op b. Division: int(a / b).",
   "complexity": "O(n)"
  },
  {
   "num": 152,
   "difficulty": "MEDIUM",
   "title": "Maximum Product Subarray",
   "pattern": "Kadane variant",
   "idea": "Track current max AND current min (a negative swaps them); best = max(best, cur_max).",
   "complexity": "O(n)"
  },
  {
   "num": 155,
   "difficulty": "MEDIUM",
   "title": "Min Stack",
   "pattern": "Design / stack",
   "idea": "Push (val, min(val, current min)) pairs, so getMin is the top's second value.",
   "complexity": "O(1) per operation"
  },
  {
   "num": 162,
   "difficulty": "MEDIUM",
   "title": "Find Peak Element",
   "pattern": "Binary search",
   "idea": "If nums[mid] < nums[mid+1], a peak is to the right (lo = mid+1); else hi = mid.",
   "complexity": "O(log n)"
  },
  {
   "num": 167,
   "difficulty": "MEDIUM",
   "title": "Two Sum II - Input Array Is Sorted",
   "pattern": "Two pointers",
   "idea": "Pointers at both ends; sum too small -> left++, too big -> right--.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 169,
   "difficulty": "EASY",
   "title": "Majority Element",
   "pattern": "Boyer-Moore voting",
   "idea": "Keep a candidate and count: +1 if same, -1 if different; new candidate when count hits 0.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 189,
   "difficulty": "MEDIUM",
   "title": "Rotate Array",
   "pattern": "Array reversal",
   "idea": "k %= n. Reverse all, reverse the first k, reverse the rest.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 198,
   "difficulty": "MEDIUM",
   "title": "House Robber",
   "pattern": "1-D DP",
   "idea": "best(i) = max(best(i-1), best(i-2) + nums[i]) - skip or rob. Two variables.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 199,
   "difficulty": "MEDIUM",
   "title": "Binary Tree Right Side View",
   "pattern": "Tree BFS",
   "idea": "Level order; take the last node of each level.",
   "complexity": "O(n)"
  },
  {
   "num": 200,
   "difficulty": "MEDIUM",
   "title": "Number of Islands",
   "pattern": "Grid DFS/BFS",
   "idea": "For each unvisited '1', count an island and DFS/BFS to mark all connected land.",
   "complexity": "O(m * n)"
  },
  {
   "num": 206,
   "difficulty": "EASY",
   "title": "Reverse Linked List",
   "pattern": "Linked list",
   "idea": "prev = None, curr = head. Save next, flip curr.next to prev, move both forward. Return prev.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 207,
   "difficulty": "MEDIUM",
   "title": "Course Schedule",
   "pattern": "Topological sort",
   "idea": "Build graph + indegrees; BFS from indegree-0 nodes. Possible if every course gets processed.",
   "complexity": "O(V + E)"
  },
  {
   "num": 209,
   "difficulty": "MEDIUM",
   "title": "Minimum Size Subarray Sum",
   "pattern": "Sliding window",
   "idea": "Grow right adding to sum; while sum >= target record length and shrink from left.",
   "complexity": "O(n)"
  },
  {
   "num": 210,
   "difficulty": "MEDIUM",
   "title": "Course Schedule II",
   "pattern": "Topological sort",
   "idea": "Same as Course Schedule but return the processing order (empty list if a cycle).",
   "complexity": "O(V + E)"
  },
  {
   "num": 215,
   "difficulty": "MEDIUM",
   "title": "Kth Largest Element in an Array",
   "pattern": "Heap / quickselect",
   "idea": "Min-heap of size k (pop when > k); answer is heap[0]. Quickselect is O(n) on average.",
   "complexity": "O(n log k)"
  },
  {
   "num": 217,
   "difficulty": "EASY",
   "title": "Contains Duplicate",
   "pattern": "Hash set",
   "idea": "Add to a set; if already there, return True.",
   "complexity": "O(n)"
  },
  {
   "num": 226,
   "difficulty": "EASY",
   "title": "Invert Binary Tree",
   "pattern": "Tree DFS",
   "idea": "Swap left and right, then recurse on both. Base case: None.",
   "complexity": "O(n)"
  },
  {
   "num": 227,
   "difficulty": "MEDIUM",
   "title": "Basic Calculator II",
   "pattern": "Stack",
   "idea": "Track last operator. Push +num / -num; for * and / apply to stack top right away. Sum the stack.",
   "complexity": "O(n)"
  },
  {
   "num": 238,
   "difficulty": "MEDIUM",
   "title": "Product of Array Except Self",
   "pattern": "Prefix / suffix",
   "idea": "Pass 1: answer[i] = product of everything left. Pass 2 (backwards): multiply in a running right product.",
   "complexity": "O(n), O(1) extra"
  },
  {
   "num": 239,
   "difficulty": "HARD",
   "title": "Sliding Window Maximum",
   "pattern": "Monotonic deque",
   "idea": "Deque of indices with decreasing values; pop smaller from back, drop out-of-window from front; front = max.",
   "complexity": "O(n)"
  },
  {
   "num": 242,
   "difficulty": "EASY",
   "title": "Valid Anagram",
   "pattern": "Hashing (count)",
   "idea": "Counter(s) == Counter(t), or a 26-length count array.",
   "complexity": "O(n)"
  },
  {
   "num": 283,
   "difficulty": "EASY",
   "title": "Move Zeroes",
   "pattern": "Two pointers (read/write)",
   "idea": "Write pointer; swap each non-zero to the write spot and move write forward.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 287,
   "difficulty": "MEDIUM",
   "title": "Find the Duplicate Number",
   "pattern": "Fast & slow pointers",
   "idea": "Treat i -> nums[i] as a linked list; Floyd's cycle finds the duplicate (cycle start).",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 295,
   "difficulty": "HARD",
   "title": "Find Median from Data Stream",
   "pattern": "Two heaps",
   "idea": "Max-heap for the low half, min-heap for the high half; keep sizes within 1. Median from the tops.",
   "complexity": "O(log n) add, O(1) median"
  },
  {
   "num": 297,
   "difficulty": "HARD",
   "title": "Serialize and Deserialize Binary Tree",
   "pattern": "Tree DFS",
   "idea": "Preorder with '#' for None, joined by commas. Rebuild by reading values in the same order with an iterator.",
   "complexity": "O(n)"
  },
  {
   "num": 300,
   "difficulty": "MEDIUM",
   "title": "Longest Increasing Subsequence",
   "pattern": "DP / binary search",
   "idea": "tails list: for each x, bisect_left to replace or append. Length of tails = answer. (O(n^2) DP also fine.)",
   "complexity": "O(n log n)"
  },
  {
   "num": 322,
   "difficulty": "MEDIUM",
   "title": "Coin Change",
   "pattern": "1-D DP",
   "idea": "dp[0] = 0, dp[a] = min(dp[a - c] + 1) over coins; inf -> return -1.",
   "complexity": "O(amount * coins)"
  },
  {
   "num": 347,
   "difficulty": "MEDIUM",
   "title": "Top K Frequent Elements",
   "pattern": "Hashing + heap / buckets",
   "idea": "Count with a map. Size-k min-heap of (count, num), or buckets where index = count, read from the top.",
   "complexity": "O(n log k) or O(n)"
  },
  {
   "num": 394,
   "difficulty": "MEDIUM",
   "title": "Decode String",
   "pattern": "Stack",
   "idea": "On '[' push (current string, number) and reset; on ']' pop and set cur = prev + cur * num.",
   "complexity": "O(output length)"
  },
  {
   "num": 415,
   "difficulty": "EASY",
   "title": "Add Strings",
   "pattern": "Math / two pointers",
   "idea": "Walk both strings from the end with a carry; build digits in a list, reverse and join.",
   "complexity": "O(max(m, n))"
  },
  {
   "num": 424,
   "difficulty": "MEDIUM",
   "title": "Longest Repeating Character Replacement",
   "pattern": "Sliding window",
   "idea": "Count map. Window valid if length - most common count <= k; shrink when invalid.",
   "complexity": "O(n)"
  },
  {
   "num": 496,
   "difficulty": "EASY",
   "title": "Next Greater Element I",
   "pattern": "Monotonic stack",
   "idea": "Monotonic stack over nums2 builds a map num -> next greater; look up each nums1 value.",
   "complexity": "O(m + n)"
  },
  {
   "num": 523,
   "difficulty": "MEDIUM",
   "title": "Continuous Subarray Sum",
   "pattern": "Prefix sum + hashmap",
   "idea": "Map prefix % k -> first index (start {0: -1}). Same remainder again with a gap >= 2 -> True.",
   "complexity": "O(n)"
  },
  {
   "num": 525,
   "difficulty": "MEDIUM",
   "title": "Contiguous Array",
   "pattern": "Prefix sum + hashmap",
   "idea": "Treat 0 as -1. Store the first index of each prefix sum; same sum again = balanced subarray.",
   "complexity": "O(n)"
  },
  {
   "num": 543,
   "difficulty": "EASY",
   "title": "Diameter of Binary Tree",
   "pattern": "Tree DFS",
   "idea": "DFS returns height; at each node update best = max(best, left + right).",
   "complexity": "O(n)"
  },
  {
   "num": 547,
   "difficulty": "MEDIUM",
   "title": "Number of Provinces",
   "pattern": "Graph DFS / union-find",
   "idea": "For each unvisited city, DFS through the matrix and count a province. Union-find also works.",
   "complexity": "O(n^2)"
  },
  {
   "num": 560,
   "difficulty": "MEDIUM",
   "title": "Subarray Sum Equals K",
   "pattern": "Prefix sum + hashmap",
   "idea": "Count map of prefix sums starting {0: 1}; count += seen[prefix - k] at each step.",
   "complexity": "O(n)"
  },
  {
   "num": 605,
   "difficulty": "EASY",
   "title": "Can Place Flowers",
   "pattern": "Greedy",
   "idea": "Plant wherever the spot and both neighbours are empty (treat the edges as empty).",
   "complexity": "O(n)"
  },
  {
   "num": 621,
   "difficulty": "MEDIUM",
   "title": "Task Scheduler",
   "pattern": "Greedy / counting",
   "idea": "max(len(tasks), (maxCount - 1) * (n + 1) + number of tasks with maxCount).",
   "complexity": "O(n)"
  },
  {
   "num": 658,
   "difficulty": "MEDIUM",
   "title": "Find K Closest Elements",
   "pattern": "Binary search",
   "idea": "Binary search the start of the k-window in [0, n-k]: compare x - arr[mid] with arr[mid+k] - x.",
   "complexity": "O(log(n - k) + k)"
  },
  {
   "num": 704,
   "difficulty": "EASY",
   "title": "Binary Search",
   "pattern": "Binary search",
   "idea": "lo, hi = 0, n-1; while lo <= hi compare nums[mid]; move lo = mid+1 or hi = mid-1.",
   "complexity": "O(log n)"
  },
  {
   "num": 735,
   "difficulty": "MEDIUM",
   "title": "Asteroid Collision",
   "pattern": "Stack",
   "idea": "Stack. While incoming moves left and top moves right, the smaller explodes (both if equal).",
   "complexity": "O(n)"
  },
  {
   "num": 739,
   "difficulty": "MEDIUM",
   "title": "Daily Temperatures",
   "pattern": "Monotonic stack",
   "idea": "Stack of indices with decreasing temps; when warmer, pop j and set answer[j] = i - j.",
   "complexity": "O(n)"
  },
  {
   "num": 875,
   "difficulty": "MEDIUM",
   "title": "Koko Eating Bananas",
   "pattern": "Binary search on answer",
   "idea": "Search speed in [1, max(piles)]; hours = sum(ceil(p / k)). Find the smallest k with hours <= h.",
   "complexity": "O(n log max)"
  },
  {
   "num": 876,
   "difficulty": "EASY",
   "title": "Middle of the Linked List",
   "pattern": "Fast & slow pointers",
   "idea": "Slow 1 step, fast 2 steps; when fast reaches the end, slow is the middle.",
   "complexity": "O(n), O(1) space"
  },
  {
   "num": 977,
   "difficulty": "EASY",
   "title": "Squares of a Sorted Array",
   "pattern": "Two pointers",
   "idea": "Biggest square is at one of the ends; fill the result from the back.",
   "complexity": "O(n)"
  },
  {
   "num": 986,
   "difficulty": "MEDIUM",
   "title": "Interval List Intersections",
   "pattern": "Two pointers / intervals",
   "idea": "Overlap = [max(starts), min(ends)] if valid; advance whichever interval ends first.",
   "complexity": "O(m + n)"
  },
  {
   "num": 987,
   "difficulty": "HARD",
   "title": "Vertical Order Traversal of a Binary Tree",
   "pattern": "Tree BFS/DFS + sort",
   "idea": "Record (col, row, val) for every node; sort; group values by column.",
   "complexity": "O(n log n)"
  },
  {
   "num": 994,
   "difficulty": "MEDIUM",
   "title": "Rotting Oranges",
   "pattern": "Multi-source BFS",
   "idea": "Queue ALL rotten oranges first; BFS by levels = minutes. If any fresh left, return -1.",
   "complexity": "O(m * n)"
  },
  {
   "num": 1004,
   "difficulty": "MEDIUM",
   "title": "Max Consecutive Ones III",
   "pattern": "Sliding window",
   "idea": "Window with at most k zeros; shrink from left when zeros > k; track max length.",
   "complexity": "O(n)"
  },
  {
   "num": 1091,
   "difficulty": "MEDIUM",
   "title": "Shortest Path in Binary Matrix",
   "pattern": "Grid BFS",
   "idea": "BFS from (0, 0) with 8 directions; first time you reach the bottom-right is the answer.",
   "complexity": "O(n^2)"
  },
  {
   "num": 1143,
   "difficulty": "MEDIUM",
   "title": "Longest Common Subsequence",
   "pattern": "2-D DP",
   "idea": "dp[i][j] = dp[i-1][j-1] + 1 if chars match, else max(dp[i-1][j], dp[i][j-1]).",
   "complexity": "O(m * n)"
  },
  {
   "num": 1249,
   "difficulty": "MEDIUM",
   "title": "Minimum Remove to Make Valid Parentheses",
   "pattern": "Stack",
   "idea": "Stack of '(' indices; unmatched ')' get marked; leftover '(' indices get marked; build without marked.",
   "complexity": "O(n)"
  },
  {
   "num": 1762,
   "difficulty": "MEDIUM",
   "title": "Buildings With an Ocean View",
   "pattern": "Monotonic scan",
   "idea": "Scan from the right with the max height so far; a building sees the ocean if taller than that max.",
   "complexity": "O(n)"
  }
 ]
};
