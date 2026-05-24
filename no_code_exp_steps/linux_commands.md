For **Experiment 1: Basic Networking Commands in Linux**, if your examiner asks for the **detailed procedure**, you can write it like this:

# Detailed Procedure

## Step 1: Open Terminal

1. Boot the Linux system (Ubuntu).
2. Log in with valid credentials.
3. Open the Terminal using:

   * Applications → Terminal
   * Or press **Ctrl + Alt + T**

---

## Step 2: Display Network Interface Information

### Command:

```bash
ifconfig
```

or

```bash
ip addr
```

### Procedure:

1. Execute the command in the terminal.
2. Observe all available network interfaces.
3. Note:

   * Interface name (eth0, enp0s3, wlan0, etc.)
   * IP address
   * MAC address
   * Interface status

### Expected Observation:

The command displays IPv4 and IPv6 addresses assigned to the system.

---

## Step 3: Configure IP Address (Temporary)

### Command:

```bash
sudo ip addr add 192.168.1.100/24 dev eth0
```

### Procedure:

1. Execute the command with administrator privileges.
2. Verify configuration using:

```bash
ip addr
```

3. Observe the newly assigned IP address.

### Expected Observation:

The specified IP address is assigned until the next reboot.

---

## Step 4: Test Network Connectivity

### Command:

```bash
ping google.com
```

or

```bash
ping 8.8.8.8
```

### Procedure:

1. Execute the ping command.
2. Observe replies from the destination.
3. Stop execution using:

```text
Ctrl + C
```

### Expected Observation:

Successful replies indicate network connectivity.

---

## Step 5: View Routing Table

### Command:

```bash
route -n
```

or

```bash
ip route
```

### Procedure:

1. Execute the command.
2. Observe:

   * Destination network
   * Gateway
   * Netmask
   * Interface

### Expected Observation:

The routing table displays the default gateway and routes to various networks.

---

## Step 6: Trace Packet Path

### Command:

```bash
traceroute google.com
```

### Procedure:

1. Execute the command.
2. Observe intermediate routers (hops).
3. Note response times for each hop.

### Expected Observation:

The path taken by packets from source to destination is displayed.

---

## Step 7: Display Active Network Connections

### Command:

```bash
netstat -an
```

### Procedure:

1. Execute the command.
2. Observe:

   * Active connections
   * Listening ports
   * Protocol information

### Expected Observation:

All current TCP and UDP connections are displayed.

---

## Step 8: Perform DNS Resolution

### Command:

```bash
nslookup google.com
```

### Procedure:

1. Execute the command.
2. Observe:

   * DNS server used
   * IP address returned

### Expected Observation:

The domain name is successfully translated into an IP address.

---

## Step 9: View ARP Table

### Command:

```bash
arp -a
```

### Procedure:

1. Execute the command.
2. Observe IP-to-MAC address mappings.
3. Note the MAC address of connected devices if available.

### Expected Observation:

The ARP cache displays mappings between IP addresses and physical MAC addresses.

---

## Step 10: Record Observations

Record the following:

* System IP address
* MAC address
* Default gateway
* DNS server
* Ping results
* Traceroute hops
* ARP table entries

---

## Step 11: Verify Results

Verify that:

* Network interfaces are detected correctly.
* IP configuration is successful.
* Internet connectivity is available.
* DNS resolution works properly.
* Routing information is displayed correctly.

This detailed procedure matches what you actually performed on **Ubuntu Linux** and is suitable for a DCN lab record and viva.
