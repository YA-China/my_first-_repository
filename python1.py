import time
def slow_function():
    time.sleep(2)
    return "Finished"
result = slow_function()
print(result)