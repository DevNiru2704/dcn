Experiment 3 in your record is divided into:

### 3.1 Design and Simulation of a Switched LAN

### 3.2 Design a VLAN-Based Switched LAN and Analyze Intra-VLAN Communication

### 3.3 Design and Simulation of Multiple Networks Using a Router

Here are detailed procedures for each.

---

# Experiment 3.1: Design and Simulation of a Switched LAN

## Procedure

### Step 1: Create the Network Topology

1. Open Cisco Packet Tracer.
2. From the **Switches** section, drag one Cisco 2960 switch into the workspace.
3. From **End Devices**, drag four PCs into the workspace.
4. Connect each PC to the switch using Copper Straight-Through cables.
5. Ensure all links turn green.

### Step 2: Configure IP Addresses

Configure the following addresses:

| Device | IP Address  | Subnet Mask   |
| ------ | ----------- | ------------- |
| PC1    | 192.168.1.1 | 255.255.255.0 |
| PC2    | 192.168.1.2 | 255.255.255.0 |
| PC3    | 192.168.1.3 | 255.255.255.0 |
| PC4    | 192.168.1.4 | 255.255.255.0 |

For each PC:

1. Click PC.
2. Open **Desktop → IP Configuration**.
3. Enter IP address and subnet mask.

### Step 3: Verify Connectivity

1. Open Command Prompt on PC1.
2. Execute:

```text
ping 192.168.1.2
ping 192.168.1.3
ping 192.168.1.4
```

3. Successful replies indicate proper connectivity.

### Step 4: Observe MAC Address Learning

1. Click the switch.
2. Open the CLI tab.
3. Enter:

```text
enable
show mac address-table
```

4. Observe dynamically learned MAC addresses.

### Step 5: Save the Project

Save the Packet Tracer file.

---

# Experiment 3.2: Design a VLAN-Based Switched LAN

## Procedure

### Step 1: Create Network Topology

1. Open Cisco Packet Tracer.
2. Place one Cisco 2960 switch.
3. Place four PCs.
4. Connect all PCs to the switch using Copper Straight-Through cables.

### Step 2: Configure IP Addresses

#### VLAN 10

| Device | IP Address   |
| ------ | ------------ |
| PC1    | 192.168.10.1 |
| PC2    | 192.168.10.2 |

#### VLAN 20

| Device | IP Address   |
| ------ | ------------ |
| PC3    | 192.168.20.1 |
| PC4    | 192.168.20.2 |

Subnet Mask for all:

```text
255.255.255.0
```

### Step 3: Create VLANs

Access switch CLI:

```text
enable
configure terminal

vlan 10
name STUDENT

vlan 20
name STAFF
```

### Step 4: Assign Ports to VLAN 10

```text
interface fa0/1
switchport mode access
switchport access vlan 10
exit

interface fa0/2
switchport mode access
switchport access vlan 10
exit
```

### Step 5: Assign Ports to VLAN 20

```text
interface fa0/3
switchport mode access
switchport access vlan 20
exit

interface fa0/4
switchport mode access
switchport access vlan 20
exit
```

### Step 6: Verify VLAN Configuration

```text
show vlan brief
```

Verify:

* Fa0/1 and Fa0/2 belong to VLAN 10.
* Fa0/3 and Fa0/4 belong to VLAN 20.

### Step 7: Test Communication

From PC1:

```text
ping 192.168.10.2
```

Successful.

From PC1:

```text
ping 192.168.20.1
```

Fails because PCs belong to different VLANs.

### Step 8: Verify MAC Table

```text
show mac address-table
```

Observe MAC entries learned for each VLAN.

---

# Experiment 3.3: Design and Simulation of Multiple Networks Using a Router

## Procedure

### Step 1: Create Network Topology

1. Open Cisco Packet Tracer.
2. Place:

   * 1 Cisco 2911 Router
   * 2 Cisco 2960 Switches
   * 4 PCs
3. Connect:

   * PC1 and PC2 to Switch 1
   * PC3 and PC4 to Switch 2
   * Switch 1 to Router G0/0
   * Switch 2 to Router G0/1

### Step 2: Configure Router Interface G0/0

```text
enable
configure terminal

interface g0/0
ip address 192.168.1.1 255.255.255.0
no shutdown
exit
```

### Step 3: Configure Router Interface G0/1

```text
interface g0/1
ip address 192.168.2.1 255.255.255.0
no shutdown
exit
```

### Step 4: Configure PCs

#### Network 1

| Device | IP           | Gateway     |
| ------ | ------------ | ----------- |
| PC1    | 192.168.1.10 | 192.168.1.1 |
| PC2    | 192.168.1.11 | 192.168.1.1 |

#### Network 2

| Device | IP           | Gateway     |
| ------ | ------------ | ----------- |
| PC3    | 192.168.2.10 | 192.168.2.1 |
| PC4    | 192.168.2.11 | 192.168.2.1 |

Subnet Mask:

```text
255.255.255.0
```

### Step 5: Verify Router Interfaces

Execute:

```text
show ip interface brief
```

Confirm interfaces are UP.

### Step 6: Test Inter-Network Communication

From PC1:

```text
ping 192.168.2.10
ping 192.168.2.11
```

From PC3:

```text
ping 192.168.1.10
ping 192.168.1.11
```

Successful replies indicate proper routing.

### Step 7: Save the Configuration

```text
write memory
```

Save the Packet Tracer project file.

These procedures are detailed enough for a lab record and viva preparation.
