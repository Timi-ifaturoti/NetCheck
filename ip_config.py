

import subprocess
import re


def get_ip_configuration():

    results = {
        "IPv4 Address": "Not found",
        "Subnet Mask": "Not found",
        "Default Gateway": "Not found",
        "DNS Servers": []
    }

    try:
        output = subprocess.check_output(
            ["ipconfig", "/all"],
            text=True
        )

        lines = output.splitlines()

        wifi_start = None

        for index, line in enumerate(lines):
            if "Wireless LAN adapter Wi-Fi:" in line:
                wifi_start = index
                break

        if wifi_start is None:
            return results

        wifi_lines = []

        for line in lines[wifi_start + 1:]:
            if re.match(r"^\S.* adapter .*:$", line):
                break

            wifi_lines.append(line)

        ipv4_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

        for index, line in enumerate(wifi_lines):

            if "IPv4 Address" in line:
                match = re.search(ipv4_pattern, line)

                if match:
                    results["IPv4 Address"] = match.group()

            elif "Subnet Mask" in line:
                match = re.search(ipv4_pattern, line)

                if match:
                    results["Subnet Mask"] = match.group()

            elif "Default Gateway" in line:
                for gateway_line in wifi_lines[index:index + 3]:
                    match = re.search(ipv4_pattern, gateway_line)

                    if match:
                        results["Default Gateway"] = match.group()
                        break

            elif "DNS Servers" in line:
                for dns_line in wifi_lines[index:index + 5]:
                    matches = re.findall(ipv4_pattern, dns_line)

                    for address in matches:
                        if address not in results["DNS Servers"]:
                            results["DNS Servers"].append(address)

    except Exception as error:
        print("Error retrieving network information:", error)

    return results


if __name__ == "__main__":
    print(get_ip_configuration())
