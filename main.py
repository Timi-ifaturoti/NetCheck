

import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os
import socket
import subprocess
from datetime import datetime

from ip_config import get_ip_configuration


# =====================================
# 1. APPLICATION SETTINGS
# =====================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("NetCheck - Network Troubleshooting Toolkit")
window.geometry("1100x700")
window.minsize(950, 600)

BG = "#07182B"
SIDEBAR = "#030D1A"
CARD = "#0B2035"
BORDER = "#1C3A54"
BLUE = "#1597E5"
HOVER = "#0878C9"
WHITE = "#FFFFFF"
MUTED = "#B8C7D9"
GREEN = "#35D879"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# =====================================
# 2. NETWORK FUNCTIONS
# =====================================

def run_ping(host):
    host = host.strip()

    if not host:
        return "Please enter a hostname or IP address."

    try:
        result = subprocess.run(
            ["ping", "-n", "4", host],
            capture_output=True,
            text=True,
            timeout=15
        )

        return result.stdout or result.stderr or "No ping output received."

    except subprocess.TimeoutExpired:
        return "Ping timed out. The destination may not be responding."

    except Exception as error:
        return f"Ping error: {error}"


def run_dns_lookup(domain):
    domain = domain.strip()

    if not domain:
        return "Please enter a domain name."

    try:
        results = socket.getaddrinfo(domain, None)

        addresses = []

        for result in results:
            address = result[4][0]

            if address not in addresses:
                addresses.append(address)

        if not addresses:
            return "No IP addresses were found."

        return (
            f"DNS Lookup Results for {domain}\n\n"
            + "\n".join(addresses)
        )

    except socket.gaierror:
        return "DNS lookup failed. Check the domain name or your connection."

    except Exception as error:
        return f"DNS error: {error}"


def get_network_connections():
    try:
        result = subprocess.run(
            ["netstat", "-ano"],
            capture_output=True,
            text=True,
            timeout=15
        )

        return result.stdout or result.stderr or "No connection information found."

    except Exception as error:
        return f"Could not retrieve connections: {error}"


def get_ip_report():
    try:
        results = get_ip_configuration()

        dns_servers = results.get("DNS Servers", [])

        if isinstance(dns_servers, list):
            dns_text = ", ".join(dns_servers) if dns_servers else "Not found"
        else:
            dns_text = str(dns_servers)

        return (
            f"IPv4 Address: {results.get('IPv4 Address', 'Not found')}\n"
            f"Subnet Mask: {results.get('Subnet Mask', 'Not found')}\n"
            f"Default Gateway: {results.get('Default Gateway', 'Not found')}\n"
            f"DNS Servers: {dns_text}"
        )

    except Exception as error:
        return f"IP configuration error: {error}"


# =====================================
# 3. LOAD ICONS
# =====================================

def load_icon(filename, size=(30, 30)):
    path = os.path.join(BASE_DIR, filename)

    try:
        img = Image.open(path)
        return ctk.CTkImage(
            light_image=img,
            dark_image=img,
            size=size
        )
    except Exception:
        print("Could not load:", filename)
        return None


home_icon = load_icon("home_icon.png", (22, 22))
ip_icon = load_icon("Ip_Config.png")
dns_icon = load_icon("DNS_Lookup.png")
ping_icon = load_icon("Ping_test.png")
connections_icon = load_icon("Network_Connection.png")
report_icon = load_icon("Network_Report.png")
about_icon = load_icon("about.png", (22, 22))


# =====================================
# 4. MAIN WINDOW LAYOUT
# =====================================

window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(0, weight=1)

sidebar = ctk.CTkFrame(
    window,
    width=235,
    corner_radius=0,
    fg_color=SIDEBAR
)

sidebar.grid(row=0, column=0, sticky="ns")
sidebar.grid_propagate(False)

logo = ctk.CTkLabel(
    sidebar,
    text="◉ NetCheck",
    font=("Arial", 25, "bold"),
    text_color=BLUE
)
logo.pack(pady=(32, 5))

subtitle = ctk.CTkLabel(
    sidebar,
    text="Network Troubleshooting Toolkit",
    font=("Arial", 10),
    text_color=WHITE
)
subtitle.pack(pady=(0, 28))


# =====================================
# 5. PAGE MANAGEMENT
# =====================================

content = ctk.CTkFrame(
    window,
    fg_color=BG,
    corner_radius=0
)

content.grid(row=0, column=1, sticky="nsew")
content.grid_rowconfigure(0, weight=1)
content.grid_columnconfigure(0, weight=1)

pages = {}


def create_page(name):
    page = ctk.CTkFrame(
        content,
        fg_color=BG,
        corner_radius=0
    )

    page.grid(row=0, column=0, sticky="nsew")
    page.grid_columnconfigure(0, weight=1)

    pages[name] = page
    return page


def show_page(name):
    pages[name].tkraise()


def page_heading(parent, title, description):
    ctk.CTkLabel(
        parent,
        text=title,
        font=("Arial", 28, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=30, pady=(35, 5))

    ctk.CTkLabel(
        parent,
        text=description,
        font=("Arial", 13),
        text_color=MUTED
    ).pack(anchor="w", padx=30, pady=(0, 25))


def information_panel(parent, title, description):
    panel = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        border_width=1,
        border_color=BORDER,
        corner_radius=12
    )

    panel.pack(fill="x", padx=30, pady=10)

    ctk.CTkLabel(
        panel,
        text=title,
        font=("Arial", 17, "bold"),
        text_color=WHITE
    ).pack(anchor="w", padx=20, pady=(18, 5))

    ctk.CTkLabel(
        panel,
        text=description,
        font=("Arial", 12),
        text_color=MUTED,
        wraplength=650,
        justify="left"
    ).pack(anchor="w", padx=20, pady=(0, 18))

    return panel


def create_results_box(parent, height=180):
    box = ctk.CTkTextbox(
        parent,
        height=height,
        corner_radius=8,
        fg_color="#061426",
        text_color=WHITE,
        font=("Consolas", 12),
        wrap="word"
    )

    box.pack(fill="both", expand=True, padx=20, pady=(0, 18))
    return box


def update_results(box, text):
    box.configure(state="normal")
    box.delete("1.0", "end")
    box.insert("1.0", text)
    box.configure(state="disabled")


# =====================================
# 6. CREATE PAGES
# =====================================

home_page = create_page("Home")
ip_page = create_page("IP Configuration")
dns_page = create_page("DNS Lookup")
ping_page = create_page("Ping Test")
connections_page = create_page("Network Connections")
report_page = create_page("Network Report")
about_page = create_page("About")


# =====================================
# 7. HOME DASHBOARD
# =====================================

home_page.grid_columnconfigure((0, 1, 2), weight=1)

welcome = ctk.CTkFrame(home_page, fg_color="transparent")
welcome.grid(
    row=0,
    column=0,
    columnspan=3,
    sticky="ew",
    padx=30,
    pady=(35, 20)
)

welcome.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    welcome,
    text="Welcome to NetCheck",
    font=("Arial", 29, "bold"),
    text_color=WHITE
).grid(row=0, column=0, sticky="w")

ctk.CTkLabel(
    welcome,
    text="A simple tool to diagnose, test and troubleshoot your network.",
    font=("Arial", 13),
    text_color=MUTED
).grid(row=1, column=0, sticky="w", pady=(8, 0))

ctk.CTkLabel(
    welcome,
    text="v1.0",
    font=("Arial", 12, "bold"),
    text_color=WHITE,
    fg_color="#123653",
    corner_radius=12,
    padx=15,
    pady=7
).grid(row=0, column=1, sticky="e")


def create_card(parent, title, description, button_text,
                icon, destination, row, column):

    card = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        border_width=1,
        border_color=BORDER,
        corner_radius=15,
        height=190
    )

    card.grid(
        row=row,
        column=column,
        padx=7,
        pady=7,
        sticky="nsew"
    )

    card.grid_propagate(False)

    ctk.CTkLabel(
        card,
        text="",
        image=icon
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        card,
        text=title,
        font=("Arial", 17, "bold"),
        text_color=WHITE
    ).pack(pady=(0, 7))

    ctk.CTkLabel(
        card,
        text=description,
        font=("Arial", 11),
        text_color=MUTED,
        justify="center",
        wraplength=200
    ).pack(padx=8, pady=(0, 10))

    ctk.CTkButton(
        card,
        text=button_text + "  ›",
        height=35,
        width=145,
        corner_radius=9,
        font=("Arial", 12, "bold"),
        fg_color=BLUE,
        hover_color=HOVER,
        command=lambda: show_page(destination)
    ).pack(pady=(0, 12))


create_card(
    home_page, "IP Configuration",
    "View your IP address, subnet mask, gateway and more.",
    "Check IP", ip_icon, "IP Configuration", 1, 0
)

create_card(
    home_page, "DNS Lookup",
    "Find the IP address associated with a domain name.",
    "Lookup DNS", dns_icon, "DNS Lookup", 1, 1
)

create_card(
    home_page, "Ping Test",
    "Test connectivity and response time to a host.",
    "Run Ping", ping_icon, "Ping Test", 1, 2
)

create_card(
    home_page, "Network Connections",
    "View active network connections and open ports.",
    "View Connections", connections_icon,
    "Network Connections", 2, 0
)

create_card(
    home_page, "Network Report",
    "Run multiple checks and generate a diagnostic report.",
    "Generate Report", report_icon,
    "Network Report", 2, 1
)

status = ctk.CTkFrame(
    home_page,
    fg_color="#0A1D30",
    corner_radius=10,
    height=48
)

status.grid(
    row=3,
    column=0,
    columnspan=3,
    sticky="ew",
    padx=7,
    pady=18
)

ctk.CTkLabel(
    status,
    text="●  System Ready",
    font=("Arial", 12, "bold"),
    text_color=GREEN
).pack(side="left", padx=15, pady=12)

ctk.CTkLabel(
    status,
    text="Python  |  NetCheck v1.0",
    font=("Arial", 11),
    text_color=MUTED
).pack(side="left")


# =====================================
# 8. IP CONFIGURATION PAGE
# =====================================

page_heading(
    ip_page,
    "IP Configuration",
    "View your computer's network configuration."
)

ip_panel = ctk.CTkFrame(
    ip_page,
    fg_color=CARD,
    border_width=1,
    border_color=BORDER,
    corner_radius=12
)
ip_panel.pack(fill="x", padx=30, pady=10)

ctk.CTkLabel(
    ip_panel,
    text="Network Information",
    font=("Arial", 17, "bold"),
    text_color=WHITE
).pack(anchor="w", padx=20, pady=(18, 8))

ip_results_box = create_results_box(ip_panel)


def run_ip_check():
    update_results(ip_results_box, get_ip_report())


ctk.CTkButton(
    ip_page,
    text="Run IP Configuration Check",
    command=run_ip_check,
    height=40,
    width=220
).pack(anchor="w", padx=30, pady=15)


# =====================================
# 9. DNS LOOKUP PAGE
# =====================================

page_heading(
    dns_page,
    "DNS Lookup",
    "Find the IP address associated with a domain name."
)

dns_panel = ctk.CTkFrame(
    dns_page,
    fg_color=CARD,
    corner_radius=12,
    border_width=1,
    border_color=BORDER
)
dns_panel.pack(fill="x", padx=30, pady=10)

ctk.CTkLabel(
    dns_panel,
    text="Enter a domain name",
    text_color=WHITE,
    font=("Arial", 15, "bold")
).pack(anchor="w", padx=20, pady=(20, 8))

dns_entry = ctk.CTkEntry(
    dns_panel,
    placeholder_text="Example: google.com",
    height=40
)
dns_entry.pack(fill="x", padx=20, pady=(0, 15))

dns_results_box = create_results_box(dns_panel, 140)


def perform_dns_lookup():
    domain = dns_entry.get()
    result = run_dns_lookup(domain)
    update_results(dns_results_box, result)


ctk.CTkButton(
    dns_panel,
    text="Lookup Domain",
    command=perform_dns_lookup
).pack(anchor="w", padx=20, pady=(0, 20))


# =====================================
# 10. PING TEST PAGE
# =====================================

page_heading(
    ping_page,
    "Ping Test",
    "Test whether a server or device is reachable."
)

ping_panel = ctk.CTkFrame(
    ping_page,
    fg_color=CARD,
    corner_radius=12,
    border_width=1,
    border_color=BORDER
)
ping_panel.pack(fill="x", padx=30, pady=10)

ctk.CTkLabel(
    ping_panel,
    text="Enter a hostname or IP address",
    text_color=WHITE,
    font=("Arial", 15, "bold")
).pack(anchor="w", padx=20, pady=(20, 8))

ping_entry = ctk.CTkEntry(
    ping_panel,
    placeholder_text="Example: google.com",
    height=40
)
ping_entry.pack(fill="x", padx=20, pady=(0, 15))

ping_results_box = create_results_box(ping_panel, 180)


def perform_ping():
    host = ping_entry.get()
    result = run_ping(host)
    update_results(ping_results_box, result)


ctk.CTkButton(
    ping_panel,
    text="Run Ping Test",
    command=perform_ping
).pack(anchor="w", padx=20, pady=(0, 20))


# =====================================
# 11. NETWORK CONNECTIONS PAGE
# =====================================

page_heading(
    connections_page,
    "Network Connections",
    "View active network connections and open ports."
)

connections_panel = ctk.CTkFrame(
    connections_page,
    fg_color=CARD,
    border_width=1,
    border_color=BORDER,
    corner_radius=12
)
connections_panel.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=10
)

ctk.CTkLabel(
    connections_panel,
    text="Active Connections and Ports",
    font=("Arial", 17, "bold"),
    text_color=WHITE
).pack(anchor="w", padx=20, pady=(18, 8))

connections_results_box = create_results_box(
    connections_panel,
    350
)


def refresh_connections():
    result = get_network_connections()
    update_results(connections_results_box, result)


ctk.CTkButton(
    connections_page,
    text="Refresh Network Connections",
    command=refresh_connections
).pack(anchor="w", padx=30, pady=15)


# =====================================
# 12. NETWORK REPORT PAGE
# =====================================

page_heading(
    report_page,
    "Network Report",
    "Generate a summary of your network diagnostics."
)

report_panel = ctk.CTkFrame(
    report_page,
    fg_color=CARD,
    border_width=1,
    border_color=BORDER,
    corner_radius=12
)
report_panel.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=10
)

ctk.CTkLabel(
    report_panel,
    text="Diagnostic Report",
    font=("Arial", 17, "bold"),
    text_color=WHITE
).pack(anchor="w", padx=20, pady=(18, 8))

report_results_box = create_results_box(
    report_panel,
    300
)


def generate_network_report():

    ip_information = get_ip_report()
    connections = get_network_connections()

    report = (
        "NETCHECK NETWORK DIAGNOSTIC REPORT\n"
        "====================================\n\n"
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        "IP CONFIGURATION\n"
        "------------------------------------\n"
        f"{ip_information}\n\n"
        "NETWORK CONNECTIONS\n"
        "------------------------------------\n"
        f"{connections}\n"
    )

    update_results(report_results_box, report)

    report_path = os.path.join(
        BASE_DIR,
        "reports"
    )

    os.makedirs(report_path, exist_ok=True)

    filename = "NetCheck_Report_" + datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    ) + ".txt"

    full_path = os.path.join(report_path, filename)

    try:
        with open(full_path, "w", encoding="utf-8") as file:
            file.write(report)

        messagebox.showinfo(
            "Report Generated",
            f"Your network report was saved here:\n{full_path}"
        )

    except Exception as error:
        messagebox.showerror(
            "Report Error",
            f"Could not save the report:\n{error}"
        )


ctk.CTkButton(
    report_page,
    text="Generate Network Report",
    command=generate_network_report,
    height=40,
    width=230
).pack(anchor="w", padx=30, pady=15)


# =====================================
# 13. ABOUT PAGE
# =====================================

page_heading(
    about_page,
    "About NetCheck",
    "Learn about this project."
)

information_panel(
    about_page,
    "NetCheck - Network Troubleshooting Toolkit",
    "NetCheck is a Python desktop application designed to help users diagnose and understand common network issues."
)

information_panel(
    about_page,
    "Technologies",
    "Python | CustomTkinter | Networking | Windows"
)

information_panel(
    about_page,
    "Project Goal",
    "The goal of this project was to take networking knowledge and create a practical troubleshooting application."
)


# =====================================
# 14. SIDEBAR NAVIGATION
# =====================================

def sidebar_button(text, icon, destination):

    button = ctk.CTkButton(
        sidebar,
        text=text,
        image=icon,
        compound="left",
        anchor="w",
        height=44,
        corner_radius=10,
        font=("Arial", 14),
        text_color=WHITE,
        fg_color=BLUE,
        hover_color=HOVER,
        command=lambda: show_page(destination)
    )

    button.pack(fill="x", padx=15, pady=5)


sidebar_button("Home", home_icon, "Home")
sidebar_button("IP Configuration", ip_icon, "IP Configuration")
sidebar_button("DNS Lookup", dns_icon, "DNS Lookup")
sidebar_button("Ping Test", ping_icon, "Ping Test")
sidebar_button("Network Connections", connections_icon, "Network Connections")
sidebar_button("Network Report", report_icon, "Network Report")
sidebar_button("About", about_icon, "About")


# =====================================
# 15. START APPLICATION
# =====================================

show_page("Home")

window.mainloop()
