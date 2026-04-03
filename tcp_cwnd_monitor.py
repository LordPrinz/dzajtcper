import os
import sys
import socket
import struct
from datetime import datetime

sys.path.insert(0, '/usr/lib/python3/dist-packages')
from bcc import BPF

if len(sys.argv) > 1:
    LOGFILE = sys.argv[1]
else:
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    LOGFILE = os.path.join(SCRIPT_DIR, "cwnd_log.csv")

def check_root():
    if os.geteuid() != 0:
        print("[ERROR] This script requires root privileges.")
        sys.exit(1)

bpf_program = r"""
#include <net/sock.h>
#include <net/tcp.h>
#include <net/inet_sock.h>
#include <bcc/proto.h>

struct data_t {
    u32 pid;
    u32 saddr;
    u32 daddr;
    u16 sport;
    u16 dport;
    u32 snd_cwnd;
};

BPF_PERF_OUTPUT(events);

int kprobe__tcp_rcv_established(struct pt_regs *ctx, struct sock *sk,
                                struct sk_buff *skb)
{
    struct data_t data = {};

    u64 id = bpf_get_current_pid_tgid();
    data.pid = id >> 32;

    /* ---- Extract addresses and ports from struct sock ---- */
    struct inet_sock *inet = (struct inet_sock *)sk;

    bpf_probe_read_kernel(&data.saddr, sizeof(data.saddr), &sk->__sk_common.skc_rcv_saddr);
    bpf_probe_read_kernel(&data.daddr, sizeof(data.daddr), &sk->__sk_common.skc_daddr);

    u16 sport_be = 0;
    bpf_probe_read_kernel(&sport_be, sizeof(sport_be), &inet->inet_sport);
    data.sport = ntohs(sport_be);

    u16 dport_be = 0;
    bpf_probe_read_kernel(&dport_be, sizeof(dport_be), &sk->__sk_common.skc_dport);
    data.dport = ntohs(dport_be);

    /* ---- Extract snd_cwnd from struct tcp_sock ---- */
    struct tcp_sock *tp = (struct tcp_sock *)sk;
    bpf_probe_read_kernel(&data.snd_cwnd, sizeof(data.snd_cwnd), &tp->snd_cwnd);

    events.perf_submit(ctx, &data, sizeof(data));
    return 0;
}
"""

def inet_ntoa(addr):
    return socket.inet_ntop(socket.AF_INET, struct.pack("I", addr))

def init_log():
    if not os.path.exists(LOGFILE):
        with open(LOGFILE, "w") as f:
            f.write("timestamp,pid,saddr,sport,daddr,dport,cwnd\n")

def print_event(cpu, data, size):
    ev = b["events"].event(data)
    ts = datetime.now().isoformat()
    line = (
        f"{ts},"
        f"{ev.pid},"
        f"{inet_ntoa(ev.saddr)},{ev.sport},"
        f"{inet_ntoa(ev.daddr)},{ev.dport},"
        f"{ev.snd_cwnd}"
    )
    print(f"{ts}  PID {ev.pid:>5}  "
          f"{inet_ntoa(ev.saddr)}:{ev.sport:>5} -> "
          f"{inet_ntoa(ev.daddr)}:{ev.dport:>5}   cwnd={ev.snd_cwnd}")
    with open(LOGFILE, "a") as f:
        f.write(line + "\n")

def main():
    check_root()
    init_log()

    global b
    b = BPF(text=bpf_program)
    b["events"].open_perf_buffer(print_event)

    print(f"Tracing tcp_rcv_established (cwnd via kprobe)... (Ctrl+C to stop)\nLog saving to {LOGFILE}\n")
    try:
        while True:
            b.perf_buffer_poll()
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__":
    main()
