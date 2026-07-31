window.SOLUTIONS = {
  "plaid": {
    "rate_limiter.py": "from collections import deque\n\nclass RateLimit:\n    def __init__(self, rate_limit):\n        if rate_limit < 0:\n            raise ValueError(\"Rate limit must be positive\")\n        self.rate_limit = rate_limit\n        self.pending_queue = deque()\n\n    def request_api(self, cost):\n        self.pending_queue.append(cost)\n\n    def emit_api(self):\n        emit_arr = []\n        current_budget = 0\n        while self.pending_queue:\n            now = self.pending_queue[0]\n            if current_budget + now > self.rate_limit:\n                break\n            emit_arr.append(self.pending_queue.popleft())\n            current_budget += now\n\n        return emit_arr\n"
  }
};