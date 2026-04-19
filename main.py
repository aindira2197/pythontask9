import random
import time
import logging

class ExponentialBackoffRetry:
    def __init__(self, max_attempts, initial_delay, max_delay, backoff_factor):
        self.max_attempts = max_attempts
        self.initial_delay = initial_delay
        self.max_delay = max_delay
        self.backoff_factor = backoff_factor
        self.logger = logging.getLogger(__name__)

    def retry(self, func, *args, **kwargs):
        attempts = 0
        delay = self.initial_delay
        while attempts < self.max_attempts:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                self.logger.error(f"Attempt {attempts+1} failed: {e}")
                attempts += 1
                delay = min(delay * self.backoff_factor, self.max_delay)
                time.sleep(delay)
                if attempts == self.max_attempts:
                    self.logger.error(f"All {self.max_attempts} attempts failed")
                    raise

def example_function():
    if random.random() < 0.5:
        raise Exception("Simulated failure")
    return "Success"

def main():
    retry = ExponentialBackoffRetry(max_attempts=5, initial_delay=1, max_delay=32, backoff_factor=2)
    print(retry.retry(example_function))

if __name__ == "__main__":
    logging.basicConfig(level=logging.ERROR)
    main()