import random
import time

def exponential_backoff_retry(max_retries=5, initial_delay=1, max_delay=32):
    def decorator(func):
        def wrapper(*args, **kwargs):
            delay = initial_delay
            retries = 0
            while retries <= max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Retry {retries+1}/{max_retries} failed with error: {str(e)}")
                    time.sleep(delay)
                    delay = min(delay * 2, max_delay)
                    retries += 1
            raise Exception(f"Max retries exceeded after {max_retries} attempts")
        return wrapper
    return decorator

@exponential_backoff_retry(max_retries=10)
def example_function():
    if random.random() < 0.5:
        raise Exception("Random error")
    else:
        return "Success"

class ExampleClass:
    @exponential_backoff_retry(max_retries=10)
    def example_method(self):
        if random.random() < 0.5:
            raise Exception("Random error")
        else:
            return "Success"

def test_example_function():
    print(example_function())

def test_example_class():
    example = ExampleClass()
    print(example.example_method())

def main():
    test_example_function()
    test_example_class()

if __name__ == "__main__":
    main()

exponential_backoff_retry(max_retries=10, initial_delay=2, max_delay=64)
example_function()
ExampleClass().example_method()