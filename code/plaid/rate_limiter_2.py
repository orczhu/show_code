from collections import deque
class Rate:
    def __init__(self, rate_limit, window):
        """
        rateLimit = 5
        window = 3
        """
        if rate_limit <= 0 or window <= 0:
            raise ValueError("Input input!")
        self.rate_limit = rate_limit
        self.window = window
        self.pending_queue = deque()
        self.current_usage = deque()
        self.current_window_usage = 0

    def request_api(self, cost):
        return self.pending_queue.append(cost)

    def emit_api(self):
        # current window is full or not
        if len(self.current_usage) == self.window:
            # remove one
            gone = self.current_usage.popleft()
            self.current_window_usage -= gone
        # emit pending one
        budget = self.rate_limit - self.current_window_usage
        emit_arr = []
        current_second_usage = 0
        while self.pending_queue:
            next_cost = self.pending_queue[0]
            if next_cost > budget:
                break
            emit_arr.append(next_cost)
            self.pending_queue.popleft()
            current_second_usage += next_cost
            budget -= next_cost
        # update current_usage
        self.current_usage.append(current_second_usage)
        self.current_window_usage += current_second_usage


        return emit_arr


if __name__ == "__main__":
    rate = Rate(5,3)
    # every emit means t tick
    rate.request_api(4)
    rate.request_api(1)
    rate.request_api(3)
    rate.request_api(3)
    print(rate.emit_api())
    print(rate.emit_api())
    print(rate.emit_api())
    print(rate.emit_api())
    print(rate.emit_api())
    print(rate.emit_api())
    print(rate.emit_api())
