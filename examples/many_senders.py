import proto_control
from time import sleep
from sys import argv

if __name__ == "__main__":
    ip = argv[1] if len(argv) > 1 else "localhost"
    uplinks = []
    uplinks.append(proto_control.uplink(ip, 8080, "test_a"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_b"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_c"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_d"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_e"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_f"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_g"))
    uplinks.append(proto_control.uplink(ip, 8080, "test_h"))

    i = 0
    while (True):
        for uplink in uplinks:
            uplink.send_message(f"test {i}", "data")
        # sleep(0.1)
        i += 1

