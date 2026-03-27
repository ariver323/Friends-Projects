# LOG TRIAGE TOOL (Intentionally flawed flow control, but runs)

logs = [
    "INFO|auth|user=tim|ip=10.0.0.5|msg=login ok",
    "WARN|auth|user=amy|ip=203.0.113.50|msg=failed password",
    "ERROR|web|user=-|ip=198.51.100.23|msg=sql injection pattern",
    "INFO|web|user=tim|ip=10.0.0.5|msg=viewed dashboard",
    "WARN|web|user=-|ip=198.51.100.23|msg=odd user agent",
    "ERROR|auth|user=bob|ip=203.0.113.50|msg=too many attempts",
]

SUSPICIOUS_NETS = ["198.51.100.", "203.0.113."]


def parse_line(line):

    parts = line.split("|")
    data = {"severity": "", "service": "", "user": "", "ip": "", "msg": ""}

    if len(parts) > 0:
        data["severity"] = parts[0]
    if len(parts) > 1:
        data["service"] = parts[1]
    if len(parts) > 2:
        # user=tim
        if "user=" in parts[2]:
            data["user"] = parts[2].split("user=")[1]
    if len(parts) > 3:
        # ip=10.0.0.5
        if "ip=" in parts[3]:
            data["ip"] = parts[3].split("ip=")[1]
    if len(parts) > 4:
        if "msg=" in parts[4]:
            data["msg"] = parts[4].split("msg=")[1]

    return data


def severity_bucket(sev):

    if sev == "INFO":
        return "low"
    elif sev == "WARN":
        return "medium"
    elif sev == "ERROR":
        return "high"
    else:
        return "unknown"


def is_suspicious_ip(ip):

    for prefix in SUSPICIOUS_NETS:
        if ip.startswith(prefix):
            return True
    return False


def triage(log_lines):
    info = 0
    warn = 0
    error = 0

    suspicious_ips = []

    for line in log_lines:
        data = parse_line(line)

        if data["severity"] == "INFO":
            info += 1
        elif data["severity"] == "WARN":
            warn += 1
        elif data["severity"] == "ERROR":
            error += 1

        if data["ip"] != "":
            if is_suspicious_ip(data["ip"]):
                suspicious_ips.append(data["ip"])

    print("=== TRIAGE REPORT ===")
    print("INFO:", info)
    print("WARN:", warn)
    print("ERROR:", error)

    print("Suspicious IPs:")
    for ip in suspicious_ips:
        print(" -", ip)

    print("======================")


if __name__ == "__main__":
    triage(logs)
