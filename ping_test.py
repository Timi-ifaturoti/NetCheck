
import subprocess


def run_ping_test(host, count=4):

    host = host.strip()

    if not host:
        return {
            "success": False,
            "output": "Please enter a website or IP address."
        }

    try:
        result = subprocess.run(
            ["ping", "-n", str(count), host],
            capture_output=True,
            text=True,
            timeout=20
        )

        return {
            "success": result.returncode == 0,
            "output": result.stdout if result.stdout else result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": "The ping test timed out."
        }

    except Exception as error:
        return {
            "success": False,
            "output": f"Error running ping test: {error}"
        }


if __name__ == "__main__":
    results = run_ping_test("google.com")
    print(results["output"])
