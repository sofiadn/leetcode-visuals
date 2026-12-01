# Sample solutions shown on the back of each problem flashcard.
# Each block starts with "# --- <problem number>". tools/build_card_code.py turns the
# blocks into cards-code.js; tools/test_solutions.py runs them against small tests.
# ListNode / TreeNode are LeetCode's usual node classes (defined in the test file).
# Naming: parameters keep LeetCode's names; everything else uses descriptive names.
from collections import Counter, OrderedDict, defaultdict, deque
from math import ceil, inf
import bisect
import heapq

# --- 1
def two_sum(nums, target):
    index_of = {}                          # value -> index where we saw it
    for index, num in enumerate(nums):
        partner = target - num
        if partner in index_of:
            return [index_of[partner], index]
        index_of[num] = index

# --- 2
def add_two_numbers(l1, l2):
    dummy = tail = ListNode(0)
    carry = 0
    while l1 or l2 or carry:
        total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
        carry, digit = divmod(total, 10)
        tail.next = tail = ListNode(digit)
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next

# --- 3
def length_of_longest_substring(s):
    last_seen = {}                         # character -> last index
    window_start = longest = 0
    for window_end, char in enumerate(s):
        if char in last_seen and last_seen[char] >= window_start:
            window_start = last_seen[char] + 1     # jump past the repeat
        last_seen[char] = window_end
        longest = max(longest, window_end - window_start + 1)
    return longest

# --- 4
def find_median_sorted_arrays(nums1, nums2):
    small, big = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
    total = len(small) + len(big)
    low, high = 0, len(small)
    while low <= high:
        take_small = (low + high) // 2              # how many from small
        take_big = (total + 1) // 2 - take_small    # the rest from big
        small_left = small[take_small - 1] if take_small else -inf
        small_right = small[take_small] if take_small < len(small) else inf
        big_left = big[take_big - 1] if take_big else -inf
        big_right = big[take_big] if take_big < len(big) else inf
        if small_left <= big_right and big_left <= small_right:
            if total % 2:
                return max(small_left, big_left)
            return (max(small_left, big_left) + min(small_right, big_right)) / 2
        if small_left > big_right:
            high = take_small - 1
        else:
            low = take_small + 1

# --- 5
def longest_palindrome(s):
    best = ""
    for center in range(len(s)):
        for left, right in ((center, center), (center, center + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left, right = left - 1, right + 1
            if right - left - 1 > len(best):
                best = s[left + 1:right]
    return best

# --- 7
def reverse(x):
    sign = -1 if x < 0 else 1
    remaining, reversed_num = abs(x), 0
    while remaining:
        last_digit = remaining % 10
        reversed_num = reversed_num * 10 + last_digit
        remaining //= 10
    reversed_num *= sign
    return reversed_num if -2**31 <= reversed_num <= 2**31 - 1 else 0

# --- 9
def is_palindrome_number(x):
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    reversed_half = 0
    while x > reversed_half:               # reverse only half the digits
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    return x == reversed_half or x == reversed_half // 10

# --- 11
def max_area(height):
    left, right, best = 0, len(height) - 1, 0
    while left < right:
        water_level = min(height[left], height[right])
        best = max(best, water_level * (right - left))
        if height[left] < height[right]:
            left += 1                      # move the shorter wall
        else:
            right -= 1
    return best

# --- 13
def roman_to_int(s):
    value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for index, symbol in enumerate(s):
        next_symbol = s[index + 1] if index + 1 < len(s) else None
        if next_symbol and value[symbol] < value[next_symbol]:
            total -= value[symbol]         # IV, IX, XL ...
        else:
            total += value[symbol]
    return total

# --- 14
def longest_common_prefix(strs):
    prefix = strs[0]
    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
    return prefix

# --- 15
def three_sum(nums):
    nums.sort()
    triplets = []
    for first in range(len(nums) - 2):
        if first > 0 and nums[first] == nums[first - 1]:
            continue                       # same first number as before
        left, right = first + 1, len(nums) - 1
        while left < right:
            total = nums[first] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([nums[first], nums[left], nums[right]])
                left += 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1              # skip duplicate lefts
    return triplets

# --- 16
def three_sum_closest(nums, target):
    nums.sort()
    closest = nums[0] + nums[1] + nums[2]
    for first in range(len(nums) - 2):
        left, right = first + 1, len(nums) - 1
        while left < right:
            total = nums[first] + nums[left] + nums[right]
            if abs(total - target) < abs(closest - target):
                closest = total
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return total
    return closest

# --- 17
def letter_combinations(digits):
    if not digits:
        return []
    letters_for = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
                   "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    combinations, path = [], []
    def backtrack(digit_index):
        if digit_index == len(digits):
            combinations.append("".join(path))
            return
        for letter in letters_for[digits[digit_index]]:
            path.append(letter)
            backtrack(digit_index + 1)
            path.pop()
    backtrack(0)
    return combinations

# --- 19
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n + 1):                 # fast gets an n+1 head start
        fast = fast.next
    while fast:
        slow, fast = slow.next, fast.next
    slow.next = slow.next.next             # skip the target node
    return dummy.next

# --- 20
def is_valid(s):
    opener_for = {")": "(", "]": "[", "}": "{"}
    open_brackets = []
    for char in s:
        if char in opener_for:
            if not open_brackets or open_brackets.pop() != opener_for[char]:
                return False
        else:
            open_brackets.append(char)
    return not open_brackets

# --- 21
def merge_two_lists(list1, list2):
    dummy = tail = ListNode(0)
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next

# --- 22
def generate_parenthesis(n):
    results = []
    def backtrack(current, open_count, close_count):
        if len(current) == 2 * n:
            results.append(current)
            return
        if open_count < n:
            backtrack(current + "(", open_count + 1, close_count)
        if close_count < open_count:
            backtrack(current + ")", open_count, close_count + 1)
    backtrack("", 0, 0)
    return results

# --- 23
def merge_k_lists(lists):
    heap = [(node.val, list_id, node) for list_id, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode(0)
    while heap:
        _, list_id, smallest = heapq.heappop(heap)
        tail.next = tail = smallest
        if smallest.next:
            heapq.heappush(heap, (smallest.next.val, list_id, smallest.next))
    return dummy.next

# --- 26
def remove_duplicates(nums):
    write = 1                              # next free spot for a new value
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write

# --- 31
def next_permutation(nums):
    pivot = len(nums) - 2
    while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
        pivot -= 1                         # first dip from the right
    if pivot >= 0:
        swap_with = len(nums) - 1
        while nums[swap_with] <= nums[pivot]:
            swap_with -= 1
        nums[pivot], nums[swap_with] = nums[swap_with], nums[pivot]
    nums[pivot + 1:] = reversed(nums[pivot + 1:])

# --- 33
def search_rotated(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[low] <= nums[mid]:                 # left half is sorted
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:                                      # right half is sorted
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1

# --- 34
def search_range(nums, target):
    first = bisect.bisect_left(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = bisect.bisect_right(nums, target) - 1
    return [first, last]

# --- 39
def combination_sum(candidates, target):
    combos, path = [], []
    def backtrack(start, remaining):
        if remaining == 0:
            combos.append(path[:])
            return
        for index in range(start, len(candidates)):
            number = candidates[index]
            if number <= remaining:
                path.append(number)
                backtrack(index, remaining - number)   # same index: reuse allowed
                path.pop()
    backtrack(0, target)
    return combos

# --- 42
def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water

# --- 46
def permute(nums):
    permutations, path, used = [], [], set()
    def backtrack():
        if len(path) == len(nums):
            permutations.append(path[:])
            return
        for num in nums:
            if num not in used:
                used.add(num); path.append(num)
                backtrack()
                used.remove(num); path.pop()
    backtrack()
    return permutations

# --- 48
def rotate_image(matrix):
    size = len(matrix)
    for row in range(size):                # transpose
        for col in range(row + 1, size):
            matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    for row in matrix:                     # reverse each row
        row.reverse()

# --- 49
def group_anagrams(strs):
    groups = defaultdict(list)             # sorted letters -> words
    for word in strs:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())

# --- 50
def my_pow(x, n):
    if n < 0:
        x, n = 1 / x, -n
    result = 1
    while n:
        if n % 2 == 1:
            result *= x
        x *= x                             # square the base
        n //= 2                            # halve the exponent
    return result

# --- 53
def max_sub_array(nums):
    current = best = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)  # extend or restart
        best = max(best, current)
    return best

# --- 54
def spiral_order(matrix):
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    return result

# --- 55
def can_jump(nums):
    farthest = 0
    for index, jump in enumerate(nums):
        if index > farthest:
            return False                   # can't even reach here
        farthest = max(farthest, index + jump)
    return True

# --- 56
def merge(intervals):
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)    # overlap: stretch it
        else:
            merged.append([start, end])
    return merged

# --- 62
def unique_paths(m, n):
    paths_in_row = [1] * n                 # top row: one way each
    for _ in range(1, m):
        for col in range(1, n):
            paths_in_row[col] += paths_in_row[col - 1]   # above + left
    return paths_in_row[-1]

# --- 70
def climb_stairs(n):
    two_back, one_back = 1, 1
    for _ in range(n - 1):
        two_back, one_back = one_back, one_back + two_back
    return one_back

# --- 71
def simplify_path(path):
    folders = []
    for part in path.split("/"):
        if part == "..":
            if folders:
                folders.pop()
        elif part and part != ".":
            folders.append(part)
    return "/" + "/".join(folders)

# --- 72
def min_distance(word1, word2):
    rows, cols = len(word1), len(word2)
    dist = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows + 1):
        dist[i][0] = i                     # delete everything
    for j in range(cols + 1):
        dist[0][j] = j                     # insert everything
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if word1[i - 1] == word2[j - 1]:
                dist[i][j] = dist[i - 1][j - 1]
            else:
                dist[i][j] = 1 + min(dist[i - 1][j],      # delete
                                     dist[i][j - 1],      # insert
                                     dist[i - 1][j - 1])  # replace
    return dist[rows][cols]

# --- 73
def set_zeroes(matrix):
    zero_rows, zero_cols = set(), set()
    for row, values in enumerate(matrix):
        for col, value in enumerate(values):
            if value == 0:
                zero_rows.add(row); zero_cols.add(col)
    for row, values in enumerate(matrix):
        for col in range(len(values)):
            if row in zero_rows or col in zero_cols:
                values[col] = 0

# --- 76
def min_window(s, t):
    still_needed = Counter(t)
    missing = len(t)
    window_start = 0
    best_len, best_start = inf, 0
    for window_end, char in enumerate(s):
        if still_needed[char] > 0:
            missing -= 1
        still_needed[char] -= 1
        while missing == 0:                        # window covers t: shrink
            if window_end - window_start + 1 < best_len:
                best_len = window_end - window_start + 1
                best_start = window_start
            leaving = s[window_start]
            still_needed[leaving] += 1
            if still_needed[leaving] > 0:
                missing += 1
            window_start += 1
    return "" if best_len == inf else s[best_start:best_start + best_len]

# --- 78
def subsets(nums):
    all_subsets, path = [], []
    def backtrack(start):
        all_subsets.append(path[:])        # save a COPY
        for index in range(start, len(nums)):
            path.append(nums[index])
            backtrack(index + 1)
            path.pop()
    backtrack(0)
    return all_subsets

# --- 88
def merge_sorted(nums1, m, nums2, n):
    last1, last2, write = m - 1, n - 1, m + n - 1
    while last2 >= 0:                      # fill from the back
        if last1 >= 0 and nums1[last1] > nums2[last2]:
            nums1[write] = nums1[last1]; last1 -= 1
        else:
            nums1[write] = nums2[last2]; last2 -= 1
        write -= 1

# --- 98
def is_valid_bst(root):
    def check(node, low, high):
        if not node:
            return True
        if not low < node.val < high:
            return False
        return (check(node.left, low, node.val) and
                check(node.right, node.val, high))
    return check(root, -inf, inf)

# --- 102
def level_order(root):
    levels, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):        # exactly this level's nodes
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        levels.append(level)
    return levels

# --- 121
def max_profit(prices):
    cheapest, best_profit = inf, 0
    for price in prices:
        cheapest = min(cheapest, price)
        best_profit = max(best_profit, price - cheapest)
    return best_profit

# --- 122
def max_profit_ii(prices):
    profit = 0
    for today, tomorrow in zip(prices, prices[1:]):
        if tomorrow > today:
            profit += tomorrow - today     # collect every rise
    return profit

# --- 125
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left, right = left + 1, right - 1
    return True

# --- 128
def longest_consecutive(nums):
    num_set, longest = set(nums), 0
    for num in num_set:
        if num - 1 not in num_set:         # only start at the beginning of a run
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)
    return longest

# --- 129
def sum_numbers(root):
    def dfs(node, number_so_far):
        if not node:
            return 0
        number_so_far = number_so_far * 10 + node.val
        if not node.left and not node.right:
            return number_so_far           # leaf: a full number
        return dfs(node.left, number_so_far) + dfs(node.right, number_so_far)
    return dfs(root, 0)

# --- 131
def partition(s):
    partitions, pieces = [], []
    def backtrack(start):
        if start == len(s):
            partitions.append(pieces[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                pieces.append(piece)
                backtrack(end)
                pieces.pop()
    backtrack(0)
    return partitions

# --- 136
def single_number(nums):
    result = 0
    for num in nums:
        result ^= num                      # pairs cancel out
    return result

# --- 141
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

# --- 143
def reorder_list(head):
    slow = fast = head                     # 1. find the middle
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    prev, current = None, slow.next        # 2. reverse the second half
    slow.next = None
    while current:
        next_node = current.next
        current.next = prev
        prev, current = current, next_node
    first, second = head, prev             # 3. merge alternately
    while second:
        first_next, second_next = first.next, second.next
        first.next, second.next = second, first_next
        first, second = first_next, second_next

# --- 146
# Version 1: OrderedDict, a dict that also remembers the ORDER keys were added.
#   move_to_end(key)       -> moves key to the back  = "most recently used"
#   popitem(last=False)    -> removes the front key  = "least recently used"
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()             # front = oldest, back = newest

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)            # just used: move to the back
        return self.cache[key]

    def put(self, key, value):
        self.cache[key] = value                # add or update
        self.cache.move_to_end(key)            # just used: move to the back
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)     # too full: drop the front (oldest)


# Version 2: what OrderedDict does for you, built by hand.
# A dict finds a node in O(1); a doubly linked list keeps the usage order
# and can unlink / relink any node in O(1).
class Node:
    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        self.prev = self.next = None

class LRUCacheFromScratch:
    def __init__(self, capacity):
        self.capacity = capacity
        self.node_for = {}                     # key -> its node in the list
        self.oldest = Node()                   # dummy at the front
        self.newest = Node()                   # dummy at the back
        self.oldest.next, self.newest.prev = self.newest, self.oldest

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_as_newest(self, node):
        last = self.newest.prev
        last.next = node; node.prev = last
        node.next = self.newest; self.newest.prev = node

    def get(self, key):
        if key not in self.node_for:
            return -1
        node = self.node_for[key]
        self._unlink(node); self._add_as_newest(node)    # just used
        return node.value

    def put(self, key, value):
        if key in self.node_for:
            self._unlink(self.node_for[key])
        node = Node(key, value)
        self.node_for[key] = node
        self._add_as_newest(node)
        if len(self.node_for) > self.capacity:
            least_recent = self.oldest.next
            self._unlink(least_recent)
            del self.node_for[least_recent.key]

# --- 150
def eval_rpn(tokens):
    stack = []
    for token in tokens:
        if token in "+-*/":
            right, left = stack.pop(), stack.pop()
            if token == "+": stack.append(left + right)
            elif token == "-": stack.append(left - right)
            elif token == "*": stack.append(left * right)
            else: stack.append(int(left / right))   # truncate toward zero
        else:
            stack.append(int(token))
    return stack[0]

# --- 152
def max_product(nums):
    current_max = current_min = best = nums[0]
    for num in nums[1:]:
        candidates = (num, current_max * num, current_min * num)
        current_max, current_min = max(candidates), min(candidates)
        best = max(best, current_max)
    return best

# --- 155
class MinStack:
    def __init__(self):
        self.stack = []                        # (value, minimum so far)

    def push(self, val):
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.stack[-1][1]

# --- 162
def find_peak_element(nums):
    low, high = 0, len(nums) - 1
    while low < high:
        mid = (low + high) // 2
        if nums[mid] < nums[mid + 1]:
            low = mid + 1                  # uphill to the right: a peak is there
        else:
            high = mid
    return low

# --- 167
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]   # 1-indexed
        if total < target:
            left += 1
        else:
            right -= 1

# --- 169
def majority_element(nums):
    candidate, votes = None, 0
    for num in nums:
        if votes == 0:
            candidate = num
        votes += 1 if num == candidate else -1
    return candidate

# --- 189
def rotate_array(nums, k):
    k %= len(nums)
    def reverse_part(start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start, end = start + 1, end - 1
    reverse_part(0, len(nums) - 1)         # reverse everything
    reverse_part(0, k - 1)                 # then the first k
    reverse_part(k, len(nums) - 1)         # then the rest

# --- 198
def rob(nums):
    best_two_back = best_one_back = 0
    for money in nums:
        best_two_back, best_one_back = best_one_back, max(best_one_back, best_two_back + money)
    return best_one_back

# --- 199
def right_side_view(root):
    view, queue = [], deque([root] if root else [])
    while queue:
        view.append(queue[-1].val)         # last node on this level
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return view

# --- 200
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    def sink(row, col):                    # flood one island
        if row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] != "1":
            return
        grid[row][col] = "0"               # mark visited
        sink(row + 1, col); sink(row - 1, col)
        sink(row, col + 1); sink(row, col - 1)
    islands = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "1":
                islands += 1
                sink(row, col)
    return islands

# --- 206
def reverse_list(head):
    prev, current = None, head
    while current:
        next_node = current.next           # save
        current.next = prev                # flip
        prev, current = current, next_node # move
    return prev

# --- 207
def can_finish(numCourses, prerequisites):
    unlocks, waiting_on = defaultdict(list), [0] * numCourses
    for course, prereq in prerequisites:   # prereq comes before course
        unlocks[prereq].append(course)
        waiting_on[course] += 1
    ready = deque(c for c in range(numCourses) if waiting_on[c] == 0)
    taken = 0
    while ready:
        course = ready.popleft()
        taken += 1
        for next_course in unlocks[course]:
            waiting_on[next_course] -= 1
            if waiting_on[next_course] == 0:
                ready.append(next_course)
    return taken == numCourses

# --- 209
def min_sub_array_len(target, nums):
    window_start = window_sum = 0
    shortest = inf
    for window_end, num in enumerate(nums):
        window_sum += num
        while window_sum >= target:
            shortest = min(shortest, window_end - window_start + 1)
            window_sum -= nums[window_start]
            window_start += 1
    return 0 if shortest == inf else shortest

# --- 210
def find_order(numCourses, prerequisites):
    unlocks, waiting_on = defaultdict(list), [0] * numCourses
    for course, prereq in prerequisites:
        unlocks[prereq].append(course)
        waiting_on[course] += 1
    ready = deque(c for c in range(numCourses) if waiting_on[c] == 0)
    order = []
    while ready:
        course = ready.popleft()
        order.append(course)
        for next_course in unlocks[course]:
            waiting_on[next_course] -= 1
            if waiting_on[next_course] == 0:
                ready.append(next_course)
    return order if len(order) == numCourses else []

# --- 215
def find_kth_largest(nums, k):
    top_k = []                             # min-heap of the k largest
    for num in nums:
        heapq.heappush(top_k, num)
        if len(top_k) > k:
            heapq.heappop(top_k)           # drop the smallest
    return top_k[0]

# --- 217
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

# --- 226
def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root

# --- 227
def calculate(s):
    stack, number, last_operator = [], 0, "+"
    for index, char in enumerate(s):
        if char.isdigit():
            number = number * 10 + int(char)
        if char in "+-*/" or index == len(s) - 1:
            if last_operator == "+": stack.append(number)
            elif last_operator == "-": stack.append(-number)
            elif last_operator == "*": stack.append(stack.pop() * number)
            else: stack.append(int(stack.pop() / number))
            last_operator, number = char, 0
    return sum(stack)

# --- 238
def product_except_self(nums):
    answer = [1] * len(nums)
    product_left = 1
    for index in range(len(nums)):         # everything to the left
        answer[index] = product_left
        product_left *= nums[index]
    product_right = 1
    for index in range(len(nums) - 1, -1, -1):   # times everything to the right
        answer[index] *= product_right
        product_right *= nums[index]
    return answer

# --- 239
def max_sliding_window(nums, k):
    candidates, maxes = deque(), []        # indexes, values decreasing
    for index, num in enumerate(nums):
        while candidates and nums[candidates[-1]] <= num:
            candidates.pop()               # knock out smaller ones
        candidates.append(index)
        if candidates[0] <= index - k:
            candidates.popleft()           # front left the window
        if index >= k - 1:
            maxes.append(nums[candidates[0]])
    return maxes

# --- 242
def is_anagram(s, t):
    return Counter(s) == Counter(t)        # same letters, same counts

# --- 283
def move_zeroes(nums):
    write = 0                              # where the next non-zero goes
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1

# --- 287
def find_duplicate(nums):
    slow = fast = nums[0]
    while True:                            # phase 1: meet inside the cycle
        slow, fast = nums[slow], nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]                         # phase 2: find the cycle start
    while slow != fast:
        slow, fast = nums[slow], nums[fast]
    return slow

# --- 295
class MedianFinder:
    def __init__(self):
        self.lower_half = []                   # max-heap (values stored negated)
        self.upper_half = []                   # min-heap

    def addNum(self, num):
        heapq.heappush(self.lower_half, -num)
        heapq.heappush(self.upper_half, -heapq.heappop(self.lower_half))
        if len(self.upper_half) > len(self.lower_half):
            heapq.heappush(self.lower_half, -heapq.heappop(self.upper_half))

    def findMedian(self):
        if len(self.lower_half) > len(self.upper_half):
            return -self.lower_half[0]
        return (-self.lower_half[0] + self.upper_half[0]) / 2

# --- 297
class Codec:
    def serialize(self, root):
        values = []
        def preorder(node):
            if not node:
                values.append("#")
                return
            values.append(str(node.val))
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ",".join(values)

    def deserialize(self, data):
        values = iter(data.split(","))
        def build():
            value = next(values)
            if value == "#":
                return None
            node = TreeNode(int(value))
            node.left, node.right = build(), build()
            return node
        return build()

# --- 300
def length_of_lis(nums):
    tails = []                             # tails[k] = smallest tail of length k+1
    for num in nums:
        position = bisect.bisect_left(tails, num)
        if position == len(tails):
            tails.append(num)
        else:
            tails[position] = num
    return len(tails)

# --- 322
def coin_change(coins, amount):
    fewest = [0] + [inf] * amount          # fewest[a] = coins needed for a
    for target in range(1, amount + 1):
        for coin in coins:
            if coin <= target:
                fewest[target] = min(fewest[target], fewest[target - coin] + 1)
    return -1 if fewest[amount] == inf else fewest[amount]

# --- 347
def top_k_frequent(nums, k):
    count = Counter(nums)
    by_frequency = [[] for _ in range(len(nums) + 1)]   # index = frequency
    for num, freq in count.items():
        by_frequency[freq].append(num)
    result = []
    for freq in range(len(by_frequency) - 1, 0, -1):
        for num in by_frequency[freq]:
            result.append(num)
            if len(result) == k:
                return result

# --- 394
def decode_string(s):
    stack, current, repeat = [], "", 0
    for char in s:
        if char.isdigit():
            repeat = repeat * 10 + int(char)
        elif char == "[":
            stack.append((current, repeat))
            current, repeat = "", 0
        elif char == "]":
            before, times = stack.pop()
            current = before + current * times
        else:
            current += char
    return current

# --- 415
def add_strings(num1, num2):
    pos1, pos2 = len(num1) - 1, len(num2) - 1   # start at the last digits
    carry, digits = 0, []
    while pos1 >= 0 or pos2 >= 0 or carry:
        total = carry
        if pos1 >= 0: total += int(num1[pos1]); pos1 -= 1
        if pos2 >= 0: total += int(num2[pos2]); pos2 -= 1
        carry, digit = divmod(total, 10)
        digits.append(str(digit))
    return "".join(reversed(digits))

# --- 424
def character_replacement(s, k):
    count = defaultdict(int)
    window_start = most_common = longest = 0
    for window_end, char in enumerate(s):
        count[char] += 1
        most_common = max(most_common, count[char])
        window_len = window_end - window_start + 1
        if window_len - most_common > k:   # too many to replace
            count[s[window_start]] -= 1
            window_start += 1
        longest = max(longest, window_end - window_start + 1)
    return longest

# --- 496
def next_greater_element(nums1, nums2):
    next_greater, waiting = {}, []         # waiting: values with no answer yet
    for num in nums2:
        while waiting and waiting[-1] < num:
            next_greater[waiting.pop()] = num
        waiting.append(num)
    return [next_greater.get(num, -1) for num in nums1]

# --- 523
def check_subarray_sum(nums, k):
    first_index = {0: -1}                  # remainder -> first index seen
    remainder = 0
    for index, num in enumerate(nums):
        remainder = (remainder + num) % k
        if remainder in first_index:
            if index - first_index[remainder] >= 2:
                return True
        else:
            first_index[remainder] = index
    return False

# --- 525
def find_max_length(nums):
    first_index = {0: -1}                  # balance -> first index seen
    balance = longest = 0
    for index, num in enumerate(nums):
        balance += 1 if num == 1 else -1
        if balance in first_index:
            longest = max(longest, index - first_index[balance])
        else:
            first_index[balance] = index
    return longest

# --- 543
def diameter_of_binary_tree(root):
    longest_path = 0
    def height(node):
        nonlocal longest_path
        if not node:
            return 0
        left_height, right_height = height(node.left), height(node.right)
        longest_path = max(longest_path, left_height + right_height)
        return 1 + max(left_height, right_height)
    height(root)
    return longest_path

# --- 547
def find_circle_num(isConnected):
    cities, visited = len(isConnected), set()
    def visit(city):
        for neighbor in range(cities):
            if isConnected[city][neighbor] and neighbor not in visited:
                visited.add(neighbor)
                visit(neighbor)
    provinces = 0
    for city in range(cities):
        if city not in visited:
            visited.add(city)
            visit(city)
            provinces += 1
    return provinces

# --- 560
def subarray_sum(nums, k):
    times_seen = {0: 1}                    # prefix sum -> how often
    prefix_sum = count = 0
    for num in nums:
        prefix_sum += num
        count += times_seen.get(prefix_sum - k, 0)
        times_seen[prefix_sum] = times_seen.get(prefix_sum, 0) + 1
    return count

# --- 605
def can_place_flowers(flowerbed, n):
    bed = [0] + flowerbed + [0]            # edges count as empty
    for spot in range(1, len(bed) - 1):
        if bed[spot - 1] == bed[spot] == bed[spot + 1] == 0:
            bed[spot] = 1
            n -= 1
    return n <= 0

# --- 621
def least_interval(tasks, n):
    counts = Counter(tasks).values()
    max_count = max(counts)
    tied_for_max = sum(1 for c in counts if c == max_count)
    frame = (max_count - 1) * (n + 1) + tied_for_max
    return max(len(tasks), frame)

# --- 658
def find_closest_elements(arr, k, x):
    low, high = 0, len(arr) - k            # search the window's start
    while low < high:
        mid = (low + high) // 2
        if x - arr[mid] > arr[mid + k] - x:
            low = mid + 1                  # window should move right
        else:
            high = mid
    return arr[low:low + k]

# --- 704
def search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# --- 735
def asteroid_collision(asteroids):
    survivors = []
    for asteroid in asteroids:
        alive = True
        while alive and asteroid < 0 and survivors and survivors[-1] > 0:
            if survivors[-1] < -asteroid:
                survivors.pop()            # top explodes, keep checking
            elif survivors[-1] == -asteroid:
                survivors.pop()            # both explode
                alive = False
            else:
                alive = False              # incoming explodes
        if alive:
            survivors.append(asteroid)
    return survivors

# --- 739
def daily_temperatures(temperatures):
    wait = [0] * len(temperatures)
    waiting_days = []                      # indexes still waiting for warmth
    for today, temp in enumerate(temperatures):
        while waiting_days and temperatures[waiting_days[-1]] < temp:
            colder_day = waiting_days.pop()
            wait[colder_day] = today - colder_day
        waiting_days.append(today)
    return wait

# --- 875
def min_eating_speed(piles, h):
    slowest, fastest = 1, max(piles)
    while slowest < fastest:
        speed = (slowest + fastest) // 2
        hours = sum(ceil(pile / speed) for pile in piles)
        if hours <= h:
            fastest = speed                # fast enough: try slower
        else:
            slowest = speed + 1
    return slowest

# --- 876
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow

# --- 977
def sorted_squares(nums):
    result = [0] * len(nums)
    left, right = 0, len(nums) - 1
    for write in range(len(nums) - 1, -1, -1):   # fill from the back
        if abs(nums[left]) > abs(nums[right]):
            result[write] = nums[left] ** 2; left += 1
        else:
            result[write] = nums[right] ** 2; right -= 1
    return result

# --- 986
def interval_intersection(firstList, secondList):
    a = b = 0                              # current interval in each list
    overlaps = []
    while a < len(firstList) and b < len(secondList):
        start = max(firstList[a][0], secondList[b][0])
        end = min(firstList[a][1], secondList[b][1])
        if start <= end:
            overlaps.append([start, end])
        if firstList[a][1] < secondList[b][1]:     # advance whichever ends first
            a += 1
        else:
            b += 1
    return overlaps

# --- 987
def vertical_traversal(root):
    nodes = []                             # (column, row, value)
    def dfs(node, row, column):
        if node:
            nodes.append((column, row, node.val))
            dfs(node.left, row + 1, column - 1)
            dfs(node.right, row + 1, column + 1)
    dfs(root, 0, 0)
    nodes.sort()
    by_column = defaultdict(list)
    for column, _, value in nodes:
        by_column[column].append(value)
    return [by_column[c] for c in sorted(by_column)]

# --- 994
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    rotten = deque((row, col) for row in range(rows) for col in range(cols) if grid[row][col] == 2)
    fresh = sum(row.count(1) for row in grid)
    minutes = 0
    while rotten and fresh:
        for _ in range(len(rotten)):       # one level = one minute
            row, col = rotten.popleft()
            for next_row, next_col in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
                if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] == 1:
                    grid[next_row][next_col] = 2
                    fresh -= 1
                    rotten.append((next_row, next_col))
        minutes += 1
    return -1 if fresh else minutes

# --- 1004
def longest_ones(nums, k):
    window_start = zeros_in_window = longest = 0
    for window_end, num in enumerate(nums):
        if num == 0:
            zeros_in_window += 1
        while zeros_in_window > k:
            if nums[window_start] == 0:
                zeros_in_window -= 1
            window_start += 1
        longest = max(longest, window_end - window_start + 1)
    return longest

# --- 1091
def shortest_path_binary_matrix(grid):
    size = len(grid)
    if grid[0][0] or grid[size - 1][size - 1]:
        return -1
    queue = deque([(0, 0, 1)])             # (row, col, path length)
    grid[0][0] = 1                         # mark visited
    while queue:
        row, col, length = queue.popleft()
        if (row, col) == (size - 1, size - 1):
            return length
        for row_step in (-1, 0, 1):
            for col_step in (-1, 0, 1):
                next_row, next_col = row + row_step, col + col_step
                if 0 <= next_row < size and 0 <= next_col < size and grid[next_row][next_col] == 0:
                    grid[next_row][next_col] = 1
                    queue.append((next_row, next_col, length + 1))
    return -1

# --- 1143
def longest_common_subsequence(text1, text2):
    rows, cols = len(text1), len(text2)
    lcs = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if text1[i - 1] == text2[j - 1]:
                lcs[i][j] = lcs[i - 1][j - 1] + 1
            else:
                lcs[i][j] = max(lcs[i - 1][j], lcs[i][j - 1])
    return lcs[rows][cols]

# --- 1249
def min_remove_to_make_valid(s):
    open_positions, to_remove = [], set()
    for index, char in enumerate(s):
        if char == "(":
            open_positions.append(index)
        elif char == ")":
            if open_positions:
                open_positions.pop()       # matched
            else:
                to_remove.add(index)       # nothing to match
    to_remove |= set(open_positions)       # opens never closed
    return "".join(char for index, char in enumerate(s) if index not in to_remove)

# --- 1762
def find_buildings(heights):
    with_view, tallest_to_right = [], 0
    for index in range(len(heights) - 1, -1, -1):
        if heights[index] > tallest_to_right:
            with_view.append(index)
            tallest_to_right = heights[index]
    return with_view[::-1]
