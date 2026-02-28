import time
import datetime

from math import floor
from db import add_record, create_table
from scapy.all import *


def ping_rtt():
    ans, unans = sr(IP(dst="64.187.238.185") / ICMP(), verbose=False, timeout=3)
    rtt = ans[0][1].time - ans[0][0].sent_time
    return rtt


def port_rtt():
    ans, unans = sr(
        IP(dst="64.187.238.185")
        / TCP(sport=32099, dport=9002)
        / "GETTING ROUND TRIP TIME, IGNORE ME!",
        verbose=False,
        timeout=3
    )
    rtt = ans[0][1].time - ans[0][0].sent_time
    return rtt


def get_rtt():
    try:
        rtt = floor(port_rtt() * 1000)
        current_time = datetime.now()
        add_record(current_time, rtt)
        print(current_time, rtt)
    except Exception as e:
        print(e)

while True:
    get_rtt()
    time.sleep(1)
