import time


class PerformanceTracker:

    def __init__(self):

        self.start_time = None
        self.first_token_time = None
        self.end_time = None

    def start(self):

        self.start_time = time.perf_counter()

    def first_token(self):

        if self.first_token_time is None:
            self.first_token_time = time.perf_counter()

    def finish(self):

        self.end_time = time.perf_counter()

    def get_metrics(self, output_tokens):

        ttft = (
            self.first_token_time - self.start_time
            if self.first_token_time else None
        )

        total_latency = self.end_time - self.start_time

        generation_time = (
            self.end_time - self.first_token_time
            if self.first_token_time else None
        )

        tps = (
            output_tokens / generation_time
            if generation_time and generation_time > 0
            else None
        )

        return {
            "ttft": ttft,
            "total_latency": total_latency,
            "generation_time": generation_time,
            "tps": tps
        }