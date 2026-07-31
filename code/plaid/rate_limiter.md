编码时间：一小时

写一个限流器，逻辑不复杂，题目意思理解清楚就好。

给系统设定一个限流额，系统每一秒只能执行的总 cost ≤ rate limit。你可以在这一秒中多次调用 requestAPI(cost) 表示"我想发一个 API 请求，花费 cost"。每秒末尾系统会调用一次 emitAPI()，表示"现在这一秒可以执行的请求有哪些"。执行的请求 cost ≤ 限流额，多余的请求要排队留到下秒继续执行。需要自己写 requestAPI(cost) 和 emitAPI()，emitAPI 要输出 arr。

Part 2 除了限流额，还有一个额外的时间窗口限制 w，表示任意连续的 w 秒中，执行过的所有请求的总 cost ≤ 限流额，用 sliding window 做。

## Test Case

**Part 1** — rate limit = 5

```
requestAPI(3)
requestAPI(2)
requestAPI(1)
requestAPI(1)
emitAPI() -> [3, 2]       # cost 加起来 = 5，刚好满额
requestAPI(2)
emitAPI() -> [1, 1, 2]    # cost 加起来 ≤ 5
```
