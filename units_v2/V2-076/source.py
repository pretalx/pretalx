  30 | def should_block_access(sa):
  31 |     # Decide for a resolved socket address tuple whether connecting to it
  32 |     # would reach a non-public network. Returns (blocked, reason).
  33 |     ip_addr = ipaddress.ip_address(sa[0])
  34 |     check_ip4 = (
  35 |         ip_addr.ipv4_mapped if getattr(ip_addr, "ipv4_mapped", None) else ip_addr
  36 |     )
  37 |     if ip_addr.is_multicast:
  38 |         return True, f"Request to multicast address {sa[0]} blocked"
  39 |     if ip_addr.is_loopback or ip_addr.is_link_local:
  40 |         return True, f"Request to local address {sa[0]} blocked"
  41 |     if ip_addr.is_private:
  42 |         return True, f"Request to private address {sa[0]} blocked"
  43 |     if check_ip4 in CGNAT_NET:
  44 |         return True, f"Request to RFC 6598 address {sa[0]} blocked"
  45 | 
  46 |     return False, None
