# DHCP DORA

DHCP automatically provides hosts with network configuration such as an IP address,
subnet mask, default gateway, DNS servers, and lease duration.

DORA is the four-step address assignment exchange:

1. **Discover** — The client does not yet have an address and broadcasts a DHCP Discover
   to find available DHCP servers.
2. **Offer** — A DHCP server responds with an offer containing a proposed address and
   configuration. The offer may be broadcast or unicast, depending on the client state,
   broadcast flag, and network/server behavior.
3. **Request** — The client indicates which offer it accepts. This is commonly broadcast
   so all DHCP servers know which offer was selected and can withdraw other offers.
4. **Acknowledge** — The selected server confirms the lease and configuration with a DHCP
   ACK. It may be broadcast or unicast depending on the exchange and client state.

## Typical ports

- DHCP server: UDP port 67
- DHCP client: UDP port 68

## Typical initial exchange

```text
Client                         DHCP server
  |                                  |
  |---- DHCPDISCOVER (broadcast) --->|
  |<--- DHCPOFFER -------------------|
  |---- DHCPREQUEST (broadcast) ---->|
  |<--- DHCPACK ---------------------|
  |                                  |
```

The diagram shows the common initial IPv4 DHCP exchange. Actual Offer and ACK delivery
can be broadcast or unicast depending on the flags and client/network conditions.

## Why broadcast is used

A new client may not yet have a usable IP address and may not know the DHCP server's
address. Broadcast messages allow the client to discover servers on the local network.
A DHCP relay agent can forward DHCP messages across routed networks.

## Troubleshooting hints

- Confirm the client is connected to the correct VLAN/subnet.
- Check that the DHCP scope has available addresses.
- Check DHCP server/relay configuration and UDP 67/68 reachability.
- Inspect the offered gateway, DNS servers, subnet mask, and lease duration.
