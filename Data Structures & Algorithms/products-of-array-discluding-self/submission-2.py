# Detailed trace: code + values at every step

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))                                    # L1
        for i in range(1, len(nums)):                              # L2
            res[i] = res[i-1] * nums[i-1]                          # L3
        postfix = 1                                                # L4
        for i in range(len(nums) - 1, -1, -1):                     # L5
            res[i] *= postfix                                      # L6
            postfix *= nums[i]                                     # L7
        return res                                                 # L8


'''

Example: `nums = [1, 2, 4, 6]`

---

## Setup

**L1** — `res = [1] * 4`

```
nums = [1, 2, 4, 6]
res  = [1, 1, 1, 1]
```

---

## Pass 1 — PREFIX loop (`L2`–`L3`)

`range(1, 4)` → `i = 1, 2, 3`. Note it starts at `1`, because `res[0]` is already correct (`1`, since there's nothing to its left).

### Iteration `i = 1`

**L3:** `res[1] = res[0] * nums[0] = 1 * 1 = 1`

```
i = 1
nums     = [1, 2, 4, 6]
res      = [1, 1, 1, 1]
            ↑  ↑
         res[0] nums[0]  → 1 * 1 = 1 written to res[1]
```

### Iteration `i = 2`

**L3:** `res[2] = res[1] * nums[1] = 1 * 2 = 2`

```
i = 2
nums     = [1, 2, 4, 6]
res      = [1, 1, 2, 1]
               ↑  ↑
            res[1] nums[1]  → 1 * 2 = 2 written to res[2]
```

### Iteration `i = 3`

**L3:** `res[3] = res[2] * nums[2] = 2 * 4 = 8`

```
i = 3
nums     = [1, 2, 4, 6]
res      = [1, 1, 2, 8]
                  ↑  ↑
               res[2] nums[2]  → 2 * 4 = 8 written to res[3]
```

### After Pass 1

```
nums = [1, 2, 4, 6]
res  = [1, 1, 2, 8]
```

Each `res[i]` = product of all elements **strictly to the left** of `i`:

| i | res[i] | equals |
|---|--------|--------|
| 0 | 1      | (empty product) |
| 1 | 1      | `nums[0]` = 1 |
| 2 | 2      | `nums[0]·nums[1]` = 1·2 |
| 3 | 8      | `nums[0]·nums[1]·nums[2]` = 1·2·4 |

---

## Pass 2 — POSTFIX loop (`L5`–`L7`)

**L4:** `postfix = 1` — represents "product of everything to the right of the current index", initially nothing.

`range(3, -1, -1)` → `i = 3, 2, 1, 0`.

### Iteration `i = 3`

**L6:** `res[3] *= postfix` → `8 * 1 = 8`
**L7:** `postfix *= nums[3]` → `1 * 6 = 6`

```
i = 3
nums     = [1, 2, 4, 6]
res      = [1, 1, 2, 8]     ← res[3] final: 8
                        ↑
postfix  = 6                (1 * nums[3]=6)
```

### Iteration `i = 2`

**L6:** `res[2] *= postfix` → `2 * 6 = 12`
**L7:** `postfix *= nums[2]` → `6 * 4 = 24`

```
i = 2
nums     = [1, 2, 4, 6]
res      = [1, 1, 12, 8]    ← res[2] final: 12
                     ↑
postfix  = 24               (6 * nums[2]=4)
```

### Iteration `i = 1`

**L6:** `res[1] *= postfix` → `1 * 24 = 24`
**L7:** `postfix *= nums[1]` → `24 * 2 = 48`

```
i = 1
nums     = [1, 2, 4, 6]
res      = [1, 24, 12, 8]   ← res[1] final: 24
                  ↑
postfix  = 48               (24 * nums[1]=2)
```

### Iteration `i = 0`

**L6:** `res[0] *= postfix` → `1 * 48 = 48`
**L7:** `postfix *= nums[0]` → `48 * 1 = 48` (no longer needed)

```
i = 0
nums     = [1, 2, 4, 6]
res      = [48, 24, 12, 8]  ← res[0] final: 48
             ↑
postfix  = 48
```

### After Pass 2

```
res = [48, 24, 12, 8]
```

**L8** returns `res`. ✅

---

## One-line cheat-sheet of the invariant

| When | `res[i]` holds | `postfix` holds |
|------|----------------|-----------------|
| After Pass 1 | product of `nums[0..i-1]` | — |
| Just before `L6` at index `i` | product of `nums[0..i-1]` | product of `nums[i+1..n-1]` |
| Just after `L6` at index `i` | product of everything except `nums[i]` ✅ | product of `nums[i+1..n-1]` |
| Just after `L7` at index `i` | final answer for `i` | product of `nums[i..n-1]` |

## Downstream verification

For each index, after the full algorithm:

```
res[0] = 48 = 2·4·6          (nums[1..3])
res[1] = 24 = 1·4·6          (nums[0] · nums[2..3])
res[2] = 12 = 1·2·6          (nums[0..1] · nums[3])
res[3] = 8  = 1·2·4          (nums[0..2])
```

## Complexity recap

- **Time:** `O(n)` — the loop bodies run `n-1` and `n` times respectively.
- **Space:** `O(1)` auxiliary — only `postfix` (an int). `res` is the required output.

The key insight to remember: **Pass 1 avoids self-multiplication by reading `nums[i-1]` (not `nums[i]`); Pass 2 avoids it by multiplying the postfix *before* folding `nums[i]` into it.** That ordering is what lets you skip division entirely.
'''