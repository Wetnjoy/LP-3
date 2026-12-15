
# A Dynamic Programming based Python Program for 0-1 Knapsack problem

def knapSack(W, wt, val, n):
  # Making the dp array (1D optimization)
  dp = [0 for _ in range(W + 1)]

  # Iterate through all items
  for i in range(1, n + 1):
    # Traverse dp array backwards
    for w in range(W, 0, -1):
       # If including item i is possible
       if wt[i - 1] <= w:
         # Take maximum of including or excluding the item
         dp[w] = max(dp[w], dp[w - wt[i - 1]] + val[i - 1])

  # Returning the maximum value of knapsack
  return dp[W]


# Driver code
val = [60, 100, 120]
wt = [10, 20, 30]
W = 50
n = len(val)
print(knapSack(W, wt, val, n))
