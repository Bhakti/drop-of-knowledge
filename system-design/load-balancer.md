# Load Balancer

# What is a Load Balancer in AWS?

A **Load Balancer** is a service that automatically distributes incoming application traffic across multiple servers (EC2 instances, containers, or IP addresses) to ensure high availability, fault tolerance, and scalability.

AWS provides this functionality through **Elastic Load Balancing (ELB)**.

---

## Why Do We Need a Load Balancer?

Without a Load Balancer:

```text
Users
   |
   v
EC2 Instance
```

If the server becomes overloaded or fails, the application becomes unavailable.

With a Load Balancer:

```text
                 Load Balancer
                      |
        ------------------------------
        |              |             |
      EC2-1          EC2-2         EC2-3
```

Traffic is distributed across multiple servers, improving performance and availability.

---

## Benefits of Load Balancing

### High Availability
- Prevents a single server from becoming a point of failure.
- Routes traffic to healthy instances.

### Scalability
- Works with Auto Scaling Groups.
- Automatically distributes traffic to newly launched instances.

### Fault Tolerance
- Detects unhealthy servers using health checks.
- Stops sending traffic to failed instances.

### Better Performance
- Prevents server overload.
- Distributes workload evenly.

---

## Types of AWS Load Balancers

### 1. Application Load Balancer (ALB)

Operates at **Layer 7 (Application Layer)**.

#### Supports
- HTTP
- HTTPS
- REST APIs
- Microservices

#### Features
- Path-based routing
- Host-based routing
- SSL termination

#### Example

```text
/api/*    --> API Service
/admin/*  --> Admin Service
/shop/*   --> Shopping Service
```

---

### 2. Network Load Balancer (NLB)

Operates at **Layer 4 (Transport Layer)**.

#### Supports
- TCP
- UDP
- TLS

#### Best For
- Very high performance applications
- Gaming
- Real-time communication

---

### 3. Gateway Load Balancer (GWLB)

Used for deploying and scaling
