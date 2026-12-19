"""Permission policy, enforced in code: which hosts, which methods, how many requests.

Every network call in the agent goes through policy.get(). It refuses anything that is not
a GET over https to a host on the allow-list, and it counts every request against a budget.
"""
import urllib.error
import urllib.request
from urllib.parse import urlparse

ALLOW_HOSTS = {"boards-api.greenhouse.io", "api.lever.co", "api.ashbyhq.com"}


class PolicyError(PermissionError):
    pass


class BudgetExhausted(RuntimeError):
    pass


class Policy:
    def __init__(self, max_requests, fetch=None):
        self.max_requests = max_requests
        self.used = 0
        self.log = []                       # every request: url, status or refusal
        self._fetch = fetch or _http_get    # tests pass a fake fetch; real runs use urllib

    def check(self, url, method="GET"):
        u = urlparse(url)
        if method != "GET":
            raise PolicyError(f"refused: method {method} (only GET is allowed)")
        if u.scheme != "https":
            raise PolicyError(f"refused: {u.scheme} (only https)")
        if u.hostname not in ALLOW_HOSTS:
            raise PolicyError(f"refused: host {u.hostname} is not on the allow-list")

    def get(self, url):
        try:
            self.check(url)
        except PolicyError as e:
            self.log.append({"url": url, "refused": str(e)})
            raise
        if self.used >= self.max_requests:
            self.log.append({"url": url, "refused": "budget exhausted"})
            raise BudgetExhausted(f"budget of {self.max_requests} requests used up")
        self.used += 1
        status, body = self._fetch(url)
        self.log.append({"url": url, "status": status})
        return status, body


def _http_get(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "dmehta1310-info7375-final-project"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return None, str(e).encode()
