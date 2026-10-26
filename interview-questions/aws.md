#

# What is AWS?
AWS (Amazon Web Services) is Amazon's cloud computing platform that provides on-demand IT services over the internet. Instead of buying and maintaining physical servers, companies can rent computing resources from AWS and pay only for what they use.

AWS = Renting servers, storage, databases, networking, and AI services from Amazon through the cloud instead of owning the infrastructure yourself.


# What are the Key Services in AWS?

* EC2 (Elastic Compute Cloud): Virtual servers for running applications.
* S3 (Simple Storage Service): Scalable object storage for files, backups, and data lakes.
* RDS (Relational Database Service): Managed databases such as MySQL, PostgreSQL, and SQL Server.
* Lambda: Serverless computing that runs code without managing servers.
* VPC (Virtual Private Cloud): Private networking in the cloud.
* EKS/ECS: Container orchestration services for Docker and Kubernetes.
* CloudFront: Content Delivery Network (CDN).
* IAM (Identity and Access Management): Security and access control.


# What are the Benefits of Using AWS?

## 1. Cost Savings
- No upfront investment in hardware.
- Pay only for the resources you use.
- Reduce operational and maintenance costs.

## 2. Scalability
- Scale resources up or down on demand.
- Handle varying workloads efficiently.

## 3. High Availability
- Multiple Regions and Availability Zones.
- Improved fault tolerance and reliability.

## 4. Security
- Identity and Access Management (IAM).
- Data encryption and compliance support.
- Enterprise-grade security controls.

## 5. Global Reach
- Deploy applications worldwide.
- Reduce latency by using nearby AWS Regions.

## 6. Managed Services
- AWS manages infrastructure, patching, and maintenance.
- Allows teams to focus on business functionality.

## 7. AI and Machine Learning
- Amazon Bedrock
- Amazon SageMaker
- Amazon Rekognition
- Amazon Textract

## 8. Monitoring and Operations
- Amazon CloudWatch for monitoring.
- AWS X-Ray for distributed tracing.
- Centralized logging and alerting.

## 9. Disaster Recovery
- Automated backups.
- Multi-region deployments.
- Faster recovery from failures.

## 10. Faster Time-to-Market
- Rapid provisioning of infrastructure.
- Accelerates product development and deployment.

## Summary
AWS enables organizations to build, deploy, scale, and secure applications quickly while reducing infrastructure costs and operational complexity.

# Types of Cloud Computing Models Offered by AWS

AWS supports three primary cloud service models:

## 1. Infrastructure as a Service (IaaS)

Provides fundamental computing resources such as:
- Virtual machines
- Storage
- Networking
- Load balancers

### AWS Examples
- Amazon EC2
- Amazon EBS
- Amazon S3
- Amazon VPC
- Elastic Load Balancer (ELB)

### Use Case
Organizations that want full control over operating systems, applications, and infrastructure configuration.

---

## 2. Platform as a Service (PaaS)

Provides a managed platform for developing, deploying, and running applications without managing underlying infrastructure.

### AWS Examples
- AWS Elastic Beanstalk
- AWS Fargate
- Amazon RDS
- AWS App Runner

### Use Case
Developers who want to focus on application development instead of server management.

---

## 3. Software as a Service (SaaS)

Provides fully managed software applications that users access through the internet.

### AWS Examples
- Amazon QuickSight
- Amazon Connect
- Amazon Chime

### Use Case
Businesses that need ready-to-use software without installing or maintaining infrastructure.

---

# Cloud Deployment Models Supported by AWS? 

## Public Cloud
- Resources are owned and operated by AWS.
- Multiple customers share AWS infrastructure securely.
- Most common AWS deployment model.

## Private Cloud
- Dedicated cloud environment for a single organization.
- Can be built using AWS Outposts.

## Hybrid Cloud
- Combines on-premises infrastructure with AWS cloud services.
- Enables gradual cloud adoption.

### AWS Services for Hybrid Cloud
- AWS Outposts
- AWS Direct Connect
- AWS Storage Gateway

---

# Summary

AWS offers the following cloud computing models:

| Model | Purpose | AWS Examples |
|---------|---------|---------|
| IaaS | Infrastructure resources | EC2, S3, VPC |
| PaaS | Application development platform | Elastic Beanstalk, RDS |
| SaaS | Ready-to-use software | QuickSight, Connect |
| Public Cloud | Shared cloud infrastructure | Standard AWS Services |
| Private Cloud | Dedicated cloud environment | AWS Outposts |
| Hybrid Cloud | On-premises + AWS integration | Direct Connect, Outposts |

## Interview Answer (Short)

AWS offers three major cloud service models:
1. Infrastructure as a Service (IaaS)
2. Platform as a Service (PaaS)
3. Software as a Service (SaaS)

Additionally, AWS supports Public Cloud, Private Cloud, and Hybrid Cloud deployment models to meet different business and regulatory requirements.

----
# What is an AWS Region?

An **AWS Region** is a geographic area around the world where AWS has multiple data centers deployed.

Each AWS Region consists of multiple isolated **Availability Zones (AZs)** that provide redundancy, fault tolerance, and high availability.

## Key Characteristics

- Located in a specific geographic area.
- Contains two or more Availability Zones.
- Physically separated from other Regions.
- Enables customers to deploy applications closer to their users.
- Helps meet data residency and compliance requirements.

## Examples of AWS Regions

| Region Name | Region Code |
|------------|-------------|
| US East (N. Virginia) | us-east-1 |
| US West (Oregon) | us-west-2 |
| Europe (Frankfurt) | eu-central-1 |
| Asia Pacific (Mumbai) | ap-south-1 |
| Asia Pacific (Singapore) | ap-southeast-1 |

## Why Are AWS Regions Important?

### Low Latency
Deploy applications closer to users for faster response times.

### Disaster Recovery
Applications can be replicated across Regions to improve resilience.

### Compliance
Organizations can keep data within specific countries or geographic boundaries.

### High Availability
Multiple Availability Zones within a Region help protect against data center failures.

## Example

A company serving customers in India may deploy its application in the **Mumbai Region (ap-south-1)**.

- EC2 instances run in Mumbai.
- Data is stored in Mumbai.
- Users experience lower latency compared to accessing resources in the US.

## Region vs Availability Zone

| AWS Region | Availability Zone |
|------------|-------------------|
| Geographic location | Individual data center or group of data centers |
| Contains multiple AZs | Part of a Region |
| Example: Mumbai (ap-south-1) | Example: ap-south-1a, ap-south-1b |

## Interview Answer (Short)

An AWS Region is a physical geographic location where AWS operates multiple data centers. Each Region contains multiple Availability Zones, enabling customers to deploy highly available, fault-tolerant, and low-latency applications close to their users.

---

# What is an Availability Zone (AZ)?

An **Availability Zone (AZ)** is one or more discrete data centers within an AWS Region that are designed to be isolated from failures in other Availability Zones.

Each Availability Zone has:
- Independent power sources
- Independent cooling systems
- Independent networking infrastructure
- High-speed, low-latency connections to other AZs within the same Region

---

## Key Characteristics

### Fault Isolation
- A failure in one Availability Zone typically does not affect other Availability Zones.

### High Availability
- Applications can be deployed across multiple AZs to improve uptime and resilience.

### Low Latency
- AZs within the same Region are connected through high-bandwidth, low-latency networks.

### Redundancy
- Data and workloads can be replicated across AZs to prevent data loss.

---

## Example

Consider the Mumbai Region:

**Region:** `ap-south-1`

Available AZs might include:
- ap-south-1a
- ap-south-1b
- ap-south-1c

You can deploy:
- Application Server 1 in `ap-south-1a`
- Application Server 2 in `ap-south-1b`
- Database Replica in `ap-south-1c`

If one Availability Zone experiences an outage, the application can continue operating from the remaining AZs.

---

## Availability Zone vs Region

| AWS Region | Availability Zone |
|------------|-------------------|
| Geographic location containing multiple data centers | One or more isolated data centers within a Region |
| Example: Mumbai (ap-south-1) | Example: ap-south-1a |
| Contains multiple AZs | Part of a Region |
| Provides geographic separation | Provides fault isolation |

---

## Why Use Multiple Availability Zones?

### Improved Availability
Applications remain accessible even if one AZ fails.

### Better Disaster Recovery
Data can be replicated across AZs.

### Load Distribution
Traffic can be distributed across servers in different AZs.

### Increased Resilience
Reduces the risk of downtime caused by a single data center failure.

---

## Real-World Architecture Example

```text
                    AWS Region (Mumbai)
                           |
      ------------------------------------------------
      |                      |                       |
   AZ-1a                  AZ-1b                 AZ-1c
      |                      |                       |
   EC2 App-1             EC2 App-2           RDS Standby
      |______________________|______________________|
                     Load Balancer
```

If AZ-1a goes down, traffic is automatically routed to resources running in AZ-1b.

---

## Interview Answer (Short)

An Availability Zone (AZ) is one or more isolated data centers within an AWS Region, each with independent power, cooling, and networking. Deploying applications across multiple Availability Zones provides high availability, fault tolerance, and business continuity.

----

# What is EC2 in AWS?

**Amazon EC2 (Elastic Compute Cloud)** is a web service that provides resizable virtual servers, known as **instances**, in the AWS cloud.

EC2 allows you to run applications without purchasing or maintaining physical hardware.

---

## Key Features of EC2

### 1. Virtual Servers
- Launch and manage virtual machines in the cloud.
- Choose operating systems such as:
  - Linux
  - Windows
  - Ubuntu
  - Red Hat

### 2. Scalability
- Scale resources up or down based on demand.
- Add more instances during peak traffic periods.

### 3. Pay-As-You-Go Pricing
- Pay only for the compute resources you use.
- No upfront hardware investment required.

### 4. Security
- Secure instances using:
  - Security Groups
  - Network ACLs
  - IAM Roles

### 5. Multiple Instance Types
- General Purpose
- Compute Optimized
- Memory Optimized
- Storage Optimized
- GPU Instances

---

## Common EC2 Components

| Component | Purpose |
|------------|----------|
| EC2 Instance | Virtual server |
| AMI (Amazon Machine Image) | Template used to launch instances |
| EBS Volume | Persistent storage attached to instances |
| Security Group | Virtual firewall |
| Key Pair | Secure SSH/RDP access |
| Elastic IP | Static public IP address |

---

## How EC2 Works

```text
User
  |
  v
Amazon EC2
  |
  +--> Launch Instance
  |
  +--> Install Application
  |
  +--> Accept User Requests
  |
  +--> Scale When Needed
```

---

## Example

Suppose you are building an online banking application:

1. Launch an EC2 instance.
2. Install Java and your application.
3. Configure Security Groups.
4. Connect to an RDS database.
5. Expose the application through a Load Balancer.

Customers can now access the application over the internet.

---

## Benefits of EC2

- Fast provisioning of servers
- Elastic scaling
- High availability
- Global deployment options
- Cost efficiency
- Full control over operating systems and applications

---

## Real-World Analogy

Think of EC2 as **renting a computer in the cloud**.

Instead of buying a physical server:
- AWS provides the hardware.
- You choose the server size.
- You install your applications.
- You pay only while the server is running.

---

## Interview Answer (Short)

Amazon EC2 (Elastic Compute Cloud) is an AWS service that provides scalable virtual servers in the cloud. It enables users to launch, manage, and scale compute resources on demand while paying only for the resources they consume.

---

# What are the Different Types of EC2 Instances?

AWS provides several categories of EC2 instances, each optimized for specific workloads.

---

## 1. General Purpose Instances

Balanced compute, memory, and networking resources.

### Instance Families
- T3, T4g
- M5, M6i, M7i

### Best For
- Web servers
- Small and medium databases
- Development and testing environments
- Enterprise applications

### Example
```text
t3.micro
m6i.large
```

---

## 2. Compute Optimized Instances

Designed for compute-intensive applications requiring high CPU performance.

### Instance Families
- C5, C6i, C7i

### Best For
- High-performance web servers
- Gaming servers
- Scientific modeling
- Batch processing

### Example
```text
c6i.large
```

---

## 3. Memory Optimized Instances

Provide large amounts of RAM for memory-intensive workloads.

### Instance Families
- R5, R6i, R7i
- X2idn
- High Memory Instances

### Best For
- In-memory databases
- Real-time analytics
- SAP HANA
- Caching solutions

### Example
```text
r6i.xlarge
```

---

## 4. Storage Optimized Instances

Optimized for applications requiring high disk throughput and low latency.

### Instance Families
- I3, I4i
- D3
- H1

### Best For
- Big data workloads
- Data warehousing
- NoSQL databases
- Distributed file systems

### Example
```text
i4i.large
```

---

## 5. Accelerated Computing Instances

Use specialized hardware accelerators such as GPUs and FPGAs.

### Instance Families
- P Series (GPU)
- G Series (Graphics)
- F Series (FPGA)
- Inf Series (Machine Learning Inference)
- Trn Series (Machine Learning Training)

### Best For
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Video Processing
- Graphics Rendering

### Example
```text
p4d.24xlarge
g5.xlarge
```

---

## EC2 Instance Categories at a Glance

| Category | Focus | Example Workloads |
|-----------|---------|------------------|
| General Purpose | Balanced CPU, Memory, Network | Web Apps, APIs |
| Compute Optimized | High CPU | Batch Jobs, Gaming |
| Memory Optimized | High RAM | Databases, Analytics |
| Storage Optimized | High I/O Storage | Hadoop, NoSQL |
| Accelerated Computing | GPU/FPGA/AI Chips | AI/ML, Rendering |

---

## Commonly Used Instances for Architects

| Family | Purpose |
|----------|---------|
| T-Series | Low-cost burstable workloads |
| M-Series | General enterprise applications |
| C-Series | CPU-intensive applications |
| R-Series | Memory-intensive workloads |
| I-Series | Storage-heavy applications |
| P-Series | Deep Learning and AI |
| G-Series | Graphics and visualization |

---

## How to Choose an EC2 Instance?

Ask these questions:

1. Is the application CPU-intensive?
   - Choose **C-Series**

2. Does it require large amounts of memory?
   - Choose **R-Series**

3. Does it perform intensive disk operations?
   - Choose **I-Series**

4. Does it need GPUs or AI acceleration?
   - Choose **P-Series** or **G-Series**

5. Is it a general business application?
   - Choose **M-Series**

6. Is it a small development or test environment?
   - Choose **T-Series**

---

## Interview Answer (Short)

AWS EC2 instances are categorized into five main types:

1. General Purpose (T, M series)
2. Compute Optimized (C series)
3. Memory Optimized (R, X series)
4. Storage Optimized (I, D, H series)
5. Accelerated Computing (P, G, F, Inf, Trn series)

Each category is optimized for specific workloads such as web applications, databases, analytics, big data processing, or AI/ML applications.

----

# What is Kubernetes / Container Orchestration?

## Container Orchestration

**Container Orchestration** is the automated management of containerized applications.

It helps organizations deploy, scale, monitor, and manage containers across multiple servers without manual intervention.

Instead of manually starting, stopping, and monitoring containers, an orchestration platform performs these tasks automatically.

---

# What is Kubernetes?

**Kubernetes (K8s)** is an open-source container orchestration platform originally developed by Google and now maintained by the Cloud Native Computing Foundation (CNCF).

It automates:
- Container deployment
- Scaling
- Load balancing
- Service discovery
- Self-healing
- Rolling updates

Kubernetes has become the industry standard for running containerized applications at scale.

---

# Why Do We Need Kubernetes?

### Without Kubernetes

```text
Server 1
 ├── Container A
 ├── Container B

Server 2
 ├── Container C

Problems:
- Manual deployment
- Manual scaling
- No self-healing
- Difficult monitoring
```

---

### With Kubernetes

```text
            Kubernetes Cluster
                   |
      --------------------------
      |            |           |
    Node 1       Node 2      Node 3
      |            |           |
    Pods         Pods        Pods
```

Benefits:
- Automatic deployments
- Automatic recovery
- Automatic scaling
- High availability

---

# Key Kubernetes Components

## 1. Cluster

A Kubernetes cluster consists of:

```text
Cluster
 ├── Control Plane
 └── Worker Nodes
```

The cluster runs and manages containerized applications.

---

## 2. Node

A Node is a machine (virtual or physical) that runs containers.

Types:
- Master/Control Plane Node
- Worker Node

---

## 3. Pod

A Pod is the smallest deployable unit in Kubernetes.

A Pod can contain:
- One container
- Multiple closely related containers

Example:

```text
Pod
 └── Spring Boot Application Container
```

---

## 4. Deployment

A Deployment manages Pods.

Responsibilities:
- Creates Pods
- Replaces failed Pods
- Supports rolling updates
- Maintains desired state

Example:

```yaml
Replicas: 3
```

Kubernetes ensures three Pods are always running.

---

## 5. Service

A Service exposes Pods to users or other applications.

Functions:
- Stable endpoint
- Internal communication
- Load balancing

---

## 6. Ingress

Provides HTTP/HTTPS routing to applications.

Example:

```text
bank.com/api
bank.com/admin
```

Can route traffic to different services.

---

# Kubernetes Features

## Self-Healing

If a Pod crashes:

```text
Pod Failed
    |
Kubernetes Detects Failure
    |
New Pod Created
```

No manual intervention required.

---

## Auto Scaling

Kubernetes can automatically increase or decrease Pods.

```text
Traffic ↑
Pods: 3 → 10

Traffic ↓
Pods: 10 → 3
```

---

## Load Balancing

Distributes requests across multiple Pods.

```text
Users
  |
Service
  |
----------------
|      |      |
Pod1  Pod2  Pod3
```

---

## Rolling Updates

Deploy new application versions without downtime.

```text
Version 1
     ↓
Version 2
```

Pods are updated gradually.

---

# Kubernetes in AWS

AWS provides managed Kubernetes through:

## Amazon EKS (Elastic Kubernetes Service)

AWS manages:
- Control Plane
- High Availability
- Security
- Upgrades

You manage:
- Applications
- Containers
- Services

---

# Docker vs Kubernetes

| Docker | Kubernetes |
|----------|-----------|
| Creates Containers | Manages Containers |
| Runs Single Containers | Runs Thousands of Containers |
| Container Runtime | Container Orchestration Platform |
| Local Development | Production Scale Deployments |

Think of:

```text
Docker = Creates Containers
Kubernetes = Manages Containers
```

---

# Real-World Banking Example

Suppose an Internet Banking platform has:

- Login Service
- Payment Service
- KYC Service
- Notification Service

Each service runs in containers.

```text
Kubernetes Cluster
|
+-- Login Pods
+-- Payment Pods
+-- KYC Pods
+-- Notification Pods
```

Benefits:
- Independent deployment
- Fault tolerance
- Auto scaling during peak transactions
- Easier microservices management

---

# Kubernetes Interview Answer (Short)

Kubernetes is an open-source container orchestration platform that automates the deployment, scaling, load balancing, and management of containerized applications. It provides features such as self-healing, auto-scaling, rolling updates, and service discovery, making it the preferred platform for running microservices and cloud-native applications at scale.

---

# Architect-Level Answer

Kubernetes is a container orchestration platform that manages the lifecycle of containers across a cluster of machines. It abstracts infrastructure complexity and provides automated scheduling, self-healing, horizontal scaling, service discovery, ingress management, and declarative deployments. In AWS, Kubernetes is commonly deployed using Amazon EKS to build highly available, scalable, and cloud-native microservices architectures.

---

# What Does Scalability Mean?

**Scalability** is the ability of a system, application, or infrastructure to handle increasing workloads by adding resources while maintaining performance.

In simple terms:

> As the number of users, transactions, or requests increases, the system can expand to handle the additional load without degradation in performance.

---

# Example

Imagine an e-commerce website.

### Normal Traffic

```text
Users: 1,000
Servers: 2
```

### Festival Sale

```text
Users: 100,000
Servers: 20
```

Additional servers are added to handle the increased demand.

This ability to grow seamlessly is called **Scalability**.

---

# Types of Scalability

## 1. Vertical Scaling (Scale Up)

Increase the resources of an existing server.

### Example

```text
Before:
4 vCPU
16 GB RAM

After:
16 vCPU
64 GB RAM
```

### Advantages
- Easy to implement.
- No architectural changes required.

### Limitations
- Hardware has limits.
- Downtime may be required.
- Expensive at large scale.

---

## 2. Horizontal Scaling (Scale Out)

Add more servers instead of upgrading an existing server.

### Example

```text
Before:
1 Server

After:
5 Servers
```

### Advantages
- Better fault tolerance.
- Higher availability.
- Virtually unlimited growth.
- Preferred in cloud-native architectures.

---

# How Scalability is Achieved in AWS

AWS provides several services that enable automatic scaling.

## 1. EC2 Auto Scaling

Automatically launches or terminates EC2 instances based on demand.

### Example

```text
CPU Usage > 70%
       |
       v
Launch New EC2 Instances
```

```text
Users
   |
   v
Load Balancer
   |
-------------------------
|           |           |
EC2-1      EC2-2      EC2-3
```

As traffic increases:
- New EC2 instances are added.
- The Load Balancer distributes traffic automatically.

---

## 2. Elastic Load Balancer (ELB)

Distributes incoming traffic across multiple instances.

```text
Users
   |
Load Balancer
   |
---------------------
|         |         |
Server1  Server2  Server3
```

Benefits:
- Prevents overload on any single server.
- Supports horizontal scaling.

---

## 3. Amazon EKS (Kubernetes)

Automatically scales containers and Pods.

### Kubernetes Horizontal Pod Autoscaler

```text
Payment Service
      |
 3 Pods Running
      |
Traffic Increases
      |
10 Pods Running
```

Applications scale automatically without manual intervention.

---

## 4. AWS Lambda

Serverless applications scale automatically.

```text
100 Requests
   |
1 Lambda Function

100,000 Requests
   |
Thousands of Lambda Executions
```

No servers need to be managed.

---

## 5. Amazon RDS Scaling

Databases can scale through:

### Vertical Scaling
```text
db.t3.medium
      →
db.r6.large
```

### Read Replicas
```text
Primary DB
     |
-----------------
|               |
Replica 1    Replica 2
```

Read traffic is distributed across replicas.

---

## 6. DynamoDB Auto Scaling

Automatically adjusts:
- Read Capacity
- Write Capacity

Based on application demand.

---

# Real-World Banking Example

Suppose a banking application usually processes:

```text
10,000 transactions/day
```

On salary day:

```text
1,000,000 transactions/day
```

AWS can automatically:

- Add EC2 instances via Auto Scaling
- Distribute traffic using ELB
- Scale Kubernetes Pods in EKS
- Increase DynamoDB throughput
- Scale Lambda executions

Result:

```text
More Users
    |
    v
More AWS Resources
    |
    v
No Downtime
```

---

# Scalability vs Availability

| Scalability | Availability |
|------------|-------------|
| Handles growth in workload | Ensures system remains operational |
| Focuses on capacity | Focuses on uptime |
| Achieved using scaling mechanisms | Achieved using redundancy and failover |

---

# Solution Architect Interview Answer

Scalability is the ability of a system to handle increasing workloads by adding resources while maintaining performance. In AWS, scalability is achieved using services such as EC2 Auto Scaling, Elastic Load Balancing, Amazon EKS, AWS Lambda, DynamoDB Auto Scaling, and Amazon RDS scaling. Modern cloud-native architectures primarily use horizontal scaling, where additional instances or containers are automatically provisioned based on demand.

---
# Vertical Scaling vs Horizontal Scaling

## Overview

| Feature | Vertical Scaling (Scale Up) | Horizontal Scaling (Scale Out) |
|----------|----------------------------|-------------------------------|
| Approach | Increase resources of an existing server | Add more servers |
| Example | 4 CPU → 16 CPU | 1 Server → 4 Servers |
| Downtime | May require downtime | Usually no downtime |
| Cost | Becomes expensive at scale | More cost-effective at scale |
| Fault Tolerance | Low | High |
| Scalability Limit | Hardware limitation | Near unlimited |
| Cloud Native Support | Limited | Excellent |
| High Availability | Difficult | Easy |
| Preferred in AWS | Sometimes | Yes |

---

# Vertical Scaling (Scale Up)

Increase the capacity of a single server by adding:

- More CPU
- More Memory (RAM)
- More Storage
- Faster Network

## Example

### Before

```text
Server-1
---------
4 vCPU
16 GB RAM
```

### After

```text
Server-1
---------
16 vCPU
64 GB RAM
```

The server becomes more powerful.

---

## AWS Example

### Amazon RDS Vertical Scaling

```text
db.t3.medium
      ↓
db.r6i.large
      ↓
db.r6i.2xlarge
```

### EC2 Vertical Scaling

```text
t3.medium
      ↓
m6i.large
      ↓
m6i.4xlarge
```

---

## Advantages

- Easy to implement
- No architectural changes
- Suitable for legacy applications
- Good for smaller workloads

---

## Disadvantages

- Hardware limits exist
- Single point of failure
- Often requires restart/downtime
- Expensive for large systems

---

# Horizontal Scaling (Scale Out)

Increase capacity by adding additional servers.

Instead of making one server bigger:

```text
1 Server
```

becomes

```text
4 Servers
```

---

## Example

### Before

```text
Users
  |
Server-1
```

### After

```text
Users
  |
Load Balancer
  |
---------------------
|         |         |
S1       S2        S3
```

Traffic is distributed across multiple servers.

---

## AWS Example

### EC2 Auto Scaling

```text
CPU > 70%
      |
      v
Add More EC2 Instances
```

```text
Before:
2 EC2 Instances

After:
10 EC2 Instances
```

---

### Kubernetes (EKS)

```text
Before:
Payment Service
3 Pods
```

```text
After:
Payment Service
15 Pods
```

---

### AWS Lambda

```text
10 Requests
   |
10 Executions
```

```text
100,000 Requests
      |
100,000 Executions
```

AWS automatically scales horizontally.

---

## Advantages

- High Availability
- No single point of failure
- Better fault tolerance
- Near-unlimited scalability
- Cloud-native architecture friendly

---

## Disadvantages

- More complex architecture
- Requires load balancing
- Requires stateless application design

---

# Visual Comparison

## Vertical Scaling

```text
          Scale Up

    Server
       |
       v

+----------------+
| 16 CPU         |
| 64 GB RAM      |
+----------------+
```

---

## Horizontal Scaling

```text
          Scale Out

      Load Balancer
             |
------------------------------
|            |             |
Server-1   Server-2     Server-3
```

---

# Which One is Preferred in AWS?

AWS strongly encourages **Horizontal Scaling** because it:

- Supports Auto Scaling Groups
- Improves fault tolerance
- Enables high availability
- Works across multiple Availability Zones
- Supports cloud-native microservices architectures

---

# Banking Application Example

## Vertical Scaling

```text
Internet Banking
        |
      EC2

4 CPU → 16 CPU
```

If the server crashes, the application is unavailable.

---

## Horizontal Scaling

```text
Customers
     |
Application Load Balancer
     |
----------------------------------
|               |                |
EC2-1         EC2-2           EC2-3
```

If one server fails:

```text
EC2-1 (Failed)
EC2-2 (Running)
EC2-3 (Running)
```

The application continues to serve users.

---

# Interview Answer (Short)

Vertical scaling increases the capacity of an existing server by adding more CPU, RAM, or storage, whereas horizontal scaling increases capacity by adding more servers and distributing the workload across them. In AWS, horizontal scaling is preferred because it provides better availability, fault tolerance, and virtually unlimited scalability through services such as Auto Scaling Groups, Elastic Load Balancers, EKS, and Lambda.

---

