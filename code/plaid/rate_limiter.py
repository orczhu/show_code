from collections import deque

class RateLimit:
    def __init__(self, rate_limit):
        if rate_limit < 0:
            raise ValueError("Rate limit must be positive")
        self.rate_limit = rate_limit
        self.pending_queue = deque()

    def request_api(self, cost):
        self.pending_queue.append(cost)

    def emit_api(self):
        emit_arr = []
        current_budget = 0
        while self.pending_queue:
            now = self.pending_queue[0]
            if current_budget + now > self.rate_limit:
                break
            emit_arr.append(self.pending_queue.popleft())
            current_budget += now

        return emit_arr
