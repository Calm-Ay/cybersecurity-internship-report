# Task 1 Working Notes — Introduction to Network Security Basics

## Research Summary Topics

- Virus
- Worm
- Trojan
- Phishing
- Firewall
- Encryption
- Secure network configuration

## Practical Checklist

- [x] Confirm firewall is enabled
- [ ] Confirm router/admin/default passwords have been changed where applicable
- [ ] Confirm Wi‑Fi encryption is WPA2 or WPA3
- [x] Capture traffic in Wireshark
- [x] Identify DNS traffic
- [x] Identify HTTP or HTTPS traffic
- [x] Identify at least one other protocol (ARP, ICMP, DHCP, etc.)
- [x] Note any unusual traffic if present

## Observed Results

- Firewall was initially inactive.
- UFW was enabled successfully.
- Firewall was confirmed active and enabled on system startup.
- Wireshark capture was performed on the `wlo1` interface.
- DNS traffic was observed.
- TLS traffic was observed.
- ICMP traffic was observed.
- No unusual or suspicious traffic was identified during the capture period.

## Evidence to Collect

- Screenshot of firewall inactive status
- Screenshot showing firewall enabled/active
- Screenshot of `ufw status verbose` after enablement if available
- Screenshot of Wireshark capture overview on `wlo1`
- Screenshot of filtered DNS traffic
- Screenshot of filtered TLS traffic
- Screenshot of filtered ICMP traffic
- Optional screenshot of secure Wi‑Fi configuration if available
- Note on WPA2/WPA3 and password/default-password security if not directly verified by screenshot

## Report Notes

### Secure configuration note

The review noted the importance of using WPA2 or WPA3 wireless encryption to help protect data transmitted over the network and reduce the risk of unauthorized access. It also highlighted the importance of changing default administrative passwords on network devices, since default credentials are widely known and can be easily exploited by attackers.

### Traffic analysis note

Network traffic was captured using Wireshark on the `wlo1` interface during normal browsing activity. DNS traffic showed domain name resolution, TLS traffic showed encrypted web communication, and ICMP traffic reflected basic diagnostic or reachability traffic. No suspicious traffic was observed during the monitoring period.

## Screenshot Mapping

- `photo_5994739804018511228_y.jpg` → Firewall enabled successfully
- `photo_5994739804018511229_y.jpg` → Wireshark interface selection / capture setup
- `photo_5994739804018511230_y.jpg` → General packet capture overview
- `photo_5994739804018511232_y.jpg` → DNS filter results
- `photo_5994739804018511233_y.jpg` → TLS filter results
- `photo_5994739804018511234_y.jpg` → ICMP filter results
- `photo_5994739804018511235_y.jpg` → Optional ping evidence supporting ICMP generation
- `photo_5994739804018511231_y.jpg` → Optional extra overview/supporting evidence

## Reflection Prompts

- How do these measures protect a small network?
- What extra protections would a larger network need?
- How would I explain everyday network security to non-technical users?
