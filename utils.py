import time
def time_cal(func):
    def wrapper(*args, **kwargs):
        if not hasattr(wrapper, "__running__"):
            wrapper.__running__ = True
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(func.__name__ +  "  took " +  str((end-start)*1000)+  " milli sec")
            del wrapper.__running__
            return result
            
        else:
            result = func(*args, **kwargs)
            return result
    return wrapper