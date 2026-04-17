import logging
import time
from functools import wraps
from fastapi import Request

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def process_request():
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            request: Request = kwargs.get("request") or (args[0] if args and isinstance(args[0], Request) else None)
            start_time = time.time()
            try:
                response = await func(*args, **kwargs)
                return response
            except Exception as e:
                logging.error(f"Error during request processing: {e}")
                raise
            finally:
                process_time = (time.time() - start_time) * 1000
                formatted_process_time = "{:.2f}".format(process_time)
                if request:
                    logging.info(f"Request: {request.method} {request.url.path} - Process Time: {formatted_process_time}ms")
                else:
                    logging.info(f"Request processed - Process Time: {formatted_process_time}ms")
        return wrapper
    return decorator