# Digital Twin

Software model of the lab network: devices, links, interfaces, IPs, VLANs, routes, ACLs, firewall rules.

Capabilities (phase 7):
- What-if: router failure, link down, OSPF change, ACL change, firewall policy
- Output: affected devices/VLANs/services, alternative paths, connectivity changes, warnings, recommendations
- Security simulation: would the IDS + firewall detect and contain a scan along this path?

Validation: compare predicted vs observed connectivity for defined test cases in the real lab.
