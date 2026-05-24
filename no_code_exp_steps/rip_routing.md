For the **RIP Routing Experiment**, here's a clean and detailed procedure suitable for your lab record.

# Detailed Procedure

## Step 1: Create the Network Topology

1. Open Cisco Packet Tracer.
2. Place the following devices in the workspace:

   * 3 Routers (Cisco 2911)
   * 3 Switches (Cisco 2960)
   * 3 PCs
3. Connect:

   * PC1 → Switch1 → Router1
   * PC2 → Switch2 → Router2
   * PC3 → Switch3 → Router3
4. Connect routers together:

   * Router1 ↔ Router2
   * Router2 ↔ Router3
5. Use Copper Straight-Through cables for PC-to-Switch and Switch-to-Router connections.
6. Use appropriate links between routers.

---

## Step 2: Configure Router Interfaces

### Router 1

```text
enable
configure terminal

interface g0/0
ip address 192.168.1.1 255.255.255.0
no shutdown

interface g0/1
ip address 10.0.0.1 255.255.255.0
no shutdown
```

### Router 2

```text
enable
configure terminal

interface g0/0
ip address 192.168.2.1 255.255.255.0
no shutdown

interface g0/1
ip address 10.0.0.2 255.255.255.0
no shutdown

interface g0/2
ip address 20.0.0.1 255.255.255.0
no shutdown
```

### Router 3

```text
enable
configure terminal

interface g0/0
ip address 192.168.3.1 255.255.255.0
no shutdown

interface g0/1
ip address 20.0.0.2 255.255.255.0
no shutdown
```

---

## Step 3: Configure PCs

### PC1

```text
IP Address : 192.168.1.2
Subnet Mask : 255.255.255.0
Default Gateway : 192.168.1.1
```

### PC2

```text
IP Address : 192.168.2.2
Subnet Mask : 255.255.255.0
Default Gateway : 192.168.2.1
```

### PC3

```text
IP Address : 192.168.3.2
Subnet Mask : 255.255.255.0
Default Gateway : 192.168.3.1
```

To configure:

1. Click PC.
2. Open **Desktop → IP Configuration**.
3. Enter IP address, subnet mask, and default gateway.

---

## Step 4: Configure RIP Routing

### Router 1

```text
router rip
version 2
no auto-summary

network 192.168.1.0
network 10.0.0.0
```

### Router 2

```text
router rip
version 2
no auto-summary

network 192.168.2.0
network 10.0.0.0
network 20.0.0.0
```

### Router 3

```text
router rip
version 2
no auto-summary

network 192.168.3.0
network 20.0.0.0
```

---

## Step 5: Verify RIP Configuration

On each router execute:

```text
show ip route
```

### Observation

Look for entries beginning with:

```text
R
```

Example:

```text
R 192.168.3.0/24 [120/1] via 20.0.0.2
```

This indicates routes learned through RIP.

---

## Step 6: Test End-to-End Connectivity

From PC1 open Command Prompt:

```text
ping 192.168.3.2
```

From PC3:

```text
ping 192.168.1.2
```

Expected result:

```text
Reply from ...
```

indicating successful communication.

---

## Step 7: Verify Dynamic Route Learning

Execute on any router:

```text
show ip route
```

Observe that:

* Routes are learned automatically.
* RIP entries are marked with **R**.
* No static routes are configured manually.

---

## Step 8: Save Configuration

On each router:

```text
write memory
```

or

```text
copy running-config startup-config
```

This saves the router configuration permanently.

---

# Result

RIP Version 2 was successfully configured. The routers exchanged routing information dynamically, routing tables were updated automatically, and communication between different LANs was verified successfully.
