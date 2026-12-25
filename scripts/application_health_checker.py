import urllib.request
import urllib.error
import ssl
import time
import argparse
from datetime import datetime

def check_health(url, certificate=None):
    print("=" * 50)
    print("       APPLICATION HEALTH CHECKER")
    print("=" * 50)
    print("Timestamp:", datetime.now())
    print("Application URL:", url)

    start = time.perf_counter()

    try:
        context = ssl.create_default_context(cafile=certificate)

        with urllib.request.urlopen(
            url, timeout=5, context=context
        ) as response:

            status = response.status
            duration = (time.perf_counter() - start) * 1000

            print("HTTP Status Code:", status)
            print(f"Response Time: {duration:.2f} ms")

            if 200 <= status < 300:
                print("Application Status: UP")
                return 0

            print("Application Status: DOWN")
            return 1

    except urllib.error.HTTPError as e:
        print("HTTP Status Code:", e.code)
        print("Application Status: DOWN")
        return 1

    except (urllib.error.URLError, OSError) as e:
        print("Application Status: DOWN")
        print("Reason:", e)
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Application Health Checker"
    )

    parser.add_argument("url", help="Application URL")
    parser.add_argument("--cert", help="TLS certificate path")

    args = parser.parse_args()

    raise SystemExit(check_health(args.url, args.cert))