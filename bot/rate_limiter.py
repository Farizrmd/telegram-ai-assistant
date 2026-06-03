"""Simple in-memory rate limiter."""

import time
from collections import defaultdict

class RateLimiter:
    def __init__(self, max_requests: int = 20, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window = window_seconds
        self.requests: dict[int, list[float]] = defaultdict(list)
    
    def is_allowed(self, user_id: int) -> bool:
        """Check if user is within rate limit."""
        now = time.time()
        # Clean old requests
        self.requests[user_id] = [
            t for t in self.requests[user_id] if now - t < self.window
        ]
        
        if len(self.requests[user_id]) >= self.max_requests:
            return False
        
        self.requests[user_id].append(now)
        return True
    
    def remaining(self, user_id: int) -> int:
        """Get remaining requests for user."""
        now = time.time()
        recent = [t for t in self.requests[user_id] if now - t < self.window]
        return max(0, self.max_requests - len(recent))
