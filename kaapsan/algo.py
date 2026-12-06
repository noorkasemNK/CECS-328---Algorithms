import re


def knapsack(C, items):
    """
    Solve the 0-1 knapsack problem using dynamic programming.

    Parameters:
    C (int): The capacity of the knapsack.
    items (list of tuples): Each tuple is (value, weight) for an item.

    Returns:
    int: The maximum value that can be achieved.
    """
    dp = [0] * (C + 1)
    for v, w in items:
        for j in range(C, w - 1, -1):
            dp[j] = max(dp[j], dp[j - w] + v)
    return dp[C]


# Dictionary to store results for each file
results = {}

for k in range(1, 11):
    file_name = f"{k}.txt"
    try:
        with open(file_name, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        results[k] = 'File not found'
        continue

    # Extract all numbers from the content
    nums = re.findall(r'\d+', content)
    if not nums:
        results[k] = 'No data'
        continue

    # First number is C
    C = int(nums[0])

    # Remaining numbers are in groups of 3: v, w, 1
    items = []
    i = 1
    while i + 2 < len(nums):
        v = int(nums[i])
        w = int(nums[i + 1])
        # Ignore the third number (always 1)
        items.append((v, w))
        i += 3

    # Compute the maximum profit
    max_profit = knapsack(C, items)
    results[k] = max_profit

# Print the results
for k, profit in results.items():
    print(f"File {k}.txt: Maximum profit = {profit}")