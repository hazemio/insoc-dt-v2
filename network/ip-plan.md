# IP & VLAN Plan

| VLAN | Name | Subnet | Notes |
|---|---|---|---|
| 10 | Management | 10.10.10.0/24 | Device management |
| 20 | Users | 10.10.20.0/24 | Endpoints |
| 30 | Servers | 10.10.30.0/24 | Critical assets |
| 40 | Security | 10.10.40.0/24 | Sensors, SIEM, platform |
| 50 | Quarantine | 10.10.50.0/24 | Isolated hosts (restricted ACL) |

## Device addressing
_TBD by the Network Engineer: loopbacks, point-to-point links, gateways, OSPF area/router-IDs._
