import socket
import subprocess
import re


def get_ip_configuration():

    results = {
        "IPv4 Address": "Not found",
        "Subnet Mask": "Not found",
        "Default Gateway": "Not found",
        "DNS Servers": "Not found"
    }

    try:
        output = subprocess.check_output(
            ["ipconfig"],
            text=True
        )

        print(output)

        lines = output.splitlines()

        for line in lines:
            if "IPv4 Address" in line:
                print(line)

    except Exception as error:
        print("Error retrieving network information:", error)


get_ip_configuration()
