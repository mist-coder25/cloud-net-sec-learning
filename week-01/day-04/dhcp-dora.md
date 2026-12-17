# DHCP DORA

DHCP automatically provides hosts with network configuration such as an IP address, subnet
mask, default gateway, DNS servers, and lease duration.

## The four steps

1. **Discover** — The client broadcasts DHCP Discover to locate available DHCP servers because
   it does not yet have a usable address or know which server to contact.
2. **Offer** — A DHCP server responds with an offered IP address and configuration. The offer
   may be broadcast or unicast depending on client state, flags, and network/server behavior.
3. **Request** — The client indicates which offer it accepts. This is commonly broadcast so
   all DHCP servers know which offer was selected.
4. **Acknowledge** — The selected server confirms the lease and configuration with DHCP ACK.
   The ACK may be broadcast or unicast depending on the exchange and client state.

## Typical ports

- DHCP server: UDP 67
- DHCP client: UDP 68

## Typical initial exchange

```text
Client                              DHCP server
  |                                      |
  |---- DHCPDISCOVER (broadcast) ------->|
  |<--- DHCPOFFER (broadcast/unicast) ---|
  |---- DHCPREQUEST (usually broadcast)->|
  |<--- DHCPACK (broadcast/unicast) -----|
  |                                      |
```

Broadcast/unicast behavior can vary with the client's broadcast flag, address state, and
implementation. A DHCP relay agent can forward DHCP messages between routed networks.

## Troubleshooting

- Confirm the client is connected to the correct VLAN/subnet.
- Check that the DHCP scope has available addresses.
- Check DHCP server/relay configuration and UDP 67/68 reachability.
- Verify the offered subnet mask, gateway, DNS servers, and lease duration.
