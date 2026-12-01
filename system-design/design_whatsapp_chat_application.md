# Design WhatsApp: A Scalable Real-Time Chat Application

*A system design deep dive covering requirements, APIs, data models, architecture, message delivery, reliability, security, media, group chat, scaling, and trade-offs.*

---

## 1. Introduction

WhatsApp is a real-time messaging platform that allows users to exchange text messages, images, videos, documents, voice notes, and other content. It also supports group conversations, delivery and read receipts, presence, typing indicators, and multi-device access.

Designing a WhatsApp-like system is challenging because it must provide a responsive user experience while handling:

- Millions of concurrently connected clients.
- Large volumes of messages with low end-to-end latency.
- Intermittent mobile connectivity and device changes.
- Reliable delivery without creating duplicate messages.
- Conversations involving two users or large groups.
- Secure communication and private message content.
- High availability across regions.
- Large-scale media upload, storage, and retrieval.

This article designs a WhatsApp-like messaging platform. It focuses on the backend architecture and the protocols between mobile clients and backend services. It is a conceptual design, not a claim about WhatsApp's proprietary implementation.

## 2. Requirements

### 2.1 Functional requirements

The system should support:

1. User registration and authentication using a phone number or another verified identity.
2. Contact discovery, subject to user privacy settings.
3. One-to-one conversations.
4. Group conversations, including membership management.
5. Sending and receiving text messages.
6. Sending images, videos, documents, and voice notes.
7. Message states: sent, delivered, and read.
8. Offline message storage and delivery when a recipient reconnects.
9. Typing indicators and online/offline presence.
10. Message history and conversation synchronisation across authorised devices.
11. Message deletion and optional disappearing-message policies.
12. Push notifications when a device is not connected.
13. Blocking, reporting, and abuse controls.

### 2.2 Non-functional requirements

| Requirement | Design objective |
|---|---|
| Low latency | Deliver online messages in near real time; target sub-second delivery in normal conditions |
| Availability | Keep core messaging available despite individual node or zone failures |
| Durability | Persist accepted messages before acknowledging successful server acceptance |
| Scalability | Scale connection handling, message processing, storage, and media independently |
| Security | Authenticate devices, authorise every operation, encrypt transport and protect stored data |
| Privacy | Minimise metadata exposure and support end-to-end encryption |
| Fault tolerance | Recover from retries, duplicate requests, network partitions, and service failures |
| Ordering | Preserve a well-defined order within a conversation |
| Observability | Trace message flow and monitor delivery latency, failures, and queue backlogs |

### 2.3 Out of scope

A first version can exclude voice/video calling, payments, stories/status updates, bots, and advanced business messaging. These can be added as separate capabilities later.

## 3. Capacity estimation

Exact traffic depends on the product's user base and usage patterns. The following figures are illustrative assumptions used to guide architecture decisions.

Assume:

- 100 million daily active users (DAU).
- 40 messages sent per active user per day, on average.
- 20% of daily messages are sent during the busiest hour.
- Average text-message payload stored by the service: 1 KB, excluding indexes and replication.
- 10% of messages contain media, with media stored separately.

### 3.1 Message throughput

Daily messages:

\[
100M \times 40 = 4B \text{ messages/day}
\]

Average messages per second:

\[
\frac{4B}{86,400} \approx 46,300 \text{ messages/second}
\]

If 20% of daily traffic occurs in the busiest hour:

\[
\frac{4B \times 0.20}{3,600} \approx 222,000 \text{ messages/second}
\]

The system should therefore be designed for hundreds of thousands of message submissions per second at peak, with headroom for bursts and growth.

### 3.2 Text storage

At 1 KB per message:

\[
4B \times 1 KB \approx 4 TB/day
\]

This is a simplified raw-payload estimate. Real storage will be higher due to indexes, replication, metadata, backups, and retention policies. A production design should also consider whether the server stores plaintext, encrypted payloads, or only encrypted message envelopes.

### 3.3 Media storage

If 10% of messages include media and the average media object is 500 KB:

\[
4B \times 0.10 \times 500 KB = 200 TB/day
\]

This illustrates why media should not be stored in the primary message database. Object storage, content delivery networks (CDNs), lifecycle policies, and media retention controls are essential.

### 3.4 Connection scale

If 30 million users are concurrently connected and a connection gateway can safely maintain 100,000 long-lived connections, the theoretical minimum is:

\[
\frac{30M}{100,000} = 300 \text{ gateways}
\]

Actual capacity must include headroom, uneven connection distribution, deployment maintenance, regional failover, and memory/CPU limits. Benchmarking is required; the assumed connection capacity is not a universal constant.

## 4. High-level architecture

The system uses persistent client connections for real-time communication, stateless application services where practical, durable message storage, and asynchronous event processing.

```mermaid
flowchart TB
    subgraph Clients
        A[Mobile Client A]
        B[Mobile Client B]
        C[Web / Desktop Client]
    end

    A <-->|TLS + WebSocket| GW[Connection Gateway]
    B <-->|TLS + WebSocket| GW
    C <-->|TLS + WebSocket| GW

    GW --> AUTH[Authentication Service]
    GW --> CHAT[Chat / Message Service]
    GW --> PRES[Presence Service]

    CHAT --> ROUTER[Conversation Router]
    ROUTER --> LOG[(Durable Message Log)]
    ROUTER --> DB[(Message Metadata Store)]
    LOG --> WORKER[Delivery Workers]
    WORKER --> GW
    WORKER --> PUSH[Push Notification Service]
    WORKER --> RECEIPT[Receipt Processor]

    A -->|HTTPS upload| MEDIA[Media Service]
    MEDIA --> OBJ[(Object Storage)]
    MEDIA --> CDN[CDN]
    B -->|HTTPS download| CDN

    CHAT --> GROUP[Group Service]
    GROUP --> GDB[(Group Metadata Store)]
    AUTH --> USER[(User / Device Store)]
```

### 4.1 Core components

| Component | Responsibility |
|---|---|
| Mobile / web clients | User interface, local message database, encryption, retries, sync |
| Load balancer | Routes new connections and HTTP requests to healthy gateways |
| Connection gateway | Maintains WebSocket connections and routes frames to backend services |
| Authentication service | Verifies user and device credentials, issues short-lived access tokens |
| Chat service | Validates send requests, enforces conversation permissions, creates message records |
| Conversation router | Determines the partition and recipient delivery destinations |
| Durable message log | Buffers accepted message events and enables replay after failures |
| Message store | Persists message metadata, encrypted payloads or references, and conversation history |
| Delivery workers | Deliver messages to active recipient devices and manage retries |
| Receipt processor | Processes delivered/read acknowledgements |
| Presence service | Tracks connection state and publishes online/offline signals |
| Group service | Manages membership, roles, and group versions |
| Media service | Issues upload/download authorisations and validates media metadata |
| Object storage / CDN | Stores and distributes media objects |
| Push notification service | Wakes or alerts disconnected devices through platform push services |

## 5. Client connection strategy

### 5.1 Why WebSocket?

Traditional HTTP request-response communication is inefficient for a chat application if the client must repeatedly poll the server for new messages.

WebSocket provides a persistent, bidirectional connection:

- The client sends a message over the connection.
- The server can push incoming messages immediately.
- The connection avoids repeated HTTP request setup.
- Heartbeats can detect stale connections.

WebSocket is a suitable default for real-time chat. A production system may also use platform-specific transports or fallback mechanisms when WebSocket connectivity is unavailable.

### 5.2 Connection lifecycle

1. The client obtains an authentication token.
2. It opens a TLS-protected WebSocket connection to a nearby connection gateway.
3. The gateway validates the token and device identity.
4. The gateway registers the connection in a distributed connection directory.
5. The client sends periodic heartbeats.
6. The gateway updates connection liveness.
7. On disconnect, the gateway removes or expires the connection registration.
8. On reconnect, the client synchronises missed messages using a durable cursor.

A connection directory can map:

`user_id + device_id -> gateway_id + connection_id + last_seen`

This directory should have a short-lived lease or TTL so that crashed gateways do not leave stale online entries indefinitely.

### 5.3 Gateway responsibilities

Gateways should be optimised for many concurrent, relatively lightweight connections. They should avoid doing expensive database operations in the network event loop.

A gateway should:

- Authenticate and validate incoming frames.
- Apply per-connection and per-user rate limits.
- Route frames to internal services.
- Push messages to connected devices.
- Enforce frame-size limits and protocol validation.
- Detect slow consumers and apply backpressure.
- Close abusive, malformed, or idle connections.

Gateways should be horizontally scalable and designed so that a gateway failure causes clients to reconnect elsewhere.

## 6. API and message protocol design

A real-time system often uses WebSocket frames for message exchange and HTTPS endpoints for operations such as media upload, login, and device management.

### 6.1 Example REST APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/v1/auth/verify` | Verify a registration challenge |
| POST | `/v1/devices` | Register a new device |
| GET | `/v1/conversations` | List the user's conversations |
| GET | `/v1/conversations/{id}/messages?cursor=...` | Fetch message history |
| POST | `/v1/media/upload-session` | Request an authorised media upload |
| POST | `/v1/groups` | Create a group |
| PATCH | `/v1/groups/{id}/members` | Add or remove members |
| POST | `/v1/devices/{id}/sync` | Request device synchronisation |

### 6.2 WebSocket message envelope

A common envelope makes messages easier to validate, route, and evolve.

```json
{
  "type": "SEND_MESSAGE",
  "request_id": "req-8f12",
  "conversation_id": "conv-1001",
  "client_message_id": "client-msg-987",
  "sender_user_id": "user-101",
  "sender_device_id": "device-1",
  "sent_at_client": "2026-11-16T10:15:30Z",
  "payload": {
    "kind": "TEXT",
    "ciphertext": "base64-encoded-encrypted-content"
  }
}
```

Important fields:

- `request_id`: identifies a request for tracing and response correlation.
- `client_message_id`: stable client-generated identifier used for idempotency.
- `conversation_id`: identifies the conversation.
- `sender_device_id`: identifies the originating device.
- `payload`: contains an encrypted message envelope or a media reference.

The server should derive the authenticated sender identity from the access token, not trust a user ID supplied in the frame.

### 6.3 Send acknowledgement

```json
{
  "type": "MESSAGE_ACCEPTED",
  "request_id": "req-8f12",
  "client_message_id": "client-msg-987",
  "server_message_id": "msg-500001",
  "conversation_sequence": 8452,
  "accepted_at": "2026-11-16T10:15:30.125Z"
}
```

The acknowledgement means the service has accepted and durably recorded the message according to its persistence policy. It does not necessarily mean the recipient has received or read it.

### 6.4 Incoming message event

```json
{
  "type": "NEW_MESSAGE",
  "server_message_id": "msg-500001",
  "conversation_id": "conv-1001",
  "conversation_sequence": 8452,
  "sender_user_id": "user-101",
  "payload": {
    "kind": "TEXT",
    "ciphertext": "base64-encoded-encrypted-content"
  }
}
```

### 6.5 Receipt event

```json
{
  "type": "MESSAGE_DELIVERED",
  "conversation_id": "conv-1001",
  "server_message_id": "msg-500001",
  "recipient_device_id": "device-2",
  "timestamp": "2026-11-16T10:15:31Z"
}
```

## 7. Data model

A relational model is useful for identity, device registration, group membership, and administrative metadata. A horizontally partitioned NoSQL or wide-column store can be suitable for high-volume message history. The choice depends on query patterns, consistency needs, and operational expertise.

### 7.1 User

```sql
CREATE TABLE users (
    user_id         VARCHAR(64) PRIMARY KEY,
    phone_hash      VARCHAR(128) UNIQUE,
    display_name    VARCHAR(128),
    status          VARCHAR(32),
    created_at      TIMESTAMP,
    updated_at      TIMESTAMP
);
```

A privacy-conscious design should avoid exposing raw phone numbers in logs or broadly replicated datasets. A keyed hash may help with lookup, but hashing strategy, key management, and enumeration resistance need careful design.

### 7.2 Device

```sql
CREATE TABLE user_devices (
    device_id       VARCHAR(64) PRIMARY KEY,
    user_id         VARCHAR(64) NOT NULL,
    device_type     VARCHAR(32),
    public_key      TEXT,
    push_token      TEXT,
    last_seen_at    TIMESTAMP,
    status          VARCHAR(32)
);
```

A user may have multiple authorised devices. Device registration and key changes must be authenticated and auditable.

### 7.3 Conversation

```sql
CREATE TABLE conversations (
    conversation_id VARCHAR(64) PRIMARY KEY,
    conversation_type VARCHAR(16), -- DIRECT or GROUP
    created_at      TIMESTAMP,
    created_by      VARCHAR(64),
    last_sequence   BIGINT
);
```

For a direct conversation, the system should enforce a canonical participant pair so that two separate conversation IDs are not accidentally created for the same pair.

### 7.4 Conversation members

```sql
CREATE TABLE conversation_members (
    conversation_id VARCHAR(64),
    user_id         VARCHAR(64),
    role            VARCHAR(32),
    joined_at       TIMESTAMP,
    left_at         TIMESTAMP,
    last_read_seq   BIGINT,
    PRIMARY KEY (conversation_id, user_id)
);
```

Membership changes should be versioned or represented as events so that delivery workers can make decisions using a consistent membership snapshot.

### 7.5 Message

```sql
CREATE TABLE messages (
    conversation_id     VARCHAR(64),
    conversation_seq    BIGINT,
    server_message_id   VARCHAR(64),
    sender_user_id      VARCHAR(64),
    sender_device_id    VARCHAR(64),
    client_message_id   VARCHAR(64),
    message_type        VARCHAR(32),
    encrypted_payload   BLOB,
    media_object_id     VARCHAR(128),
    created_at          TIMESTAMP,
    expires_at          TIMESTAMP,
    PRIMARY KEY (conversation_id, conversation_seq),
    UNIQUE (sender_user_id, sender_device_id, client_message_id)
);
```

The primary key supports ordered reads within a conversation. The unique key helps prevent duplicate message creation when a client retries after a timeout.

For a distributed database, the physical partition key and clustering key should be chosen carefully. A very large group or unusually active conversation can become a hot partition. Mitigations include partition bucketing, splitting storage by time range, or using a dedicated path for very large conversations.

### 7.6 Message receipts

```sql
CREATE TABLE message_receipts (
    conversation_id     VARCHAR(64),
    server_message_id   VARCHAR(64),
    recipient_user_id   VARCHAR(64),
    recipient_device_id VARCHAR(64),
    receipt_type        VARCHAR(16), -- DELIVERED or READ
    receipt_at          TIMESTAMP,
    PRIMARY KEY (
        conversation_id,
        server_message_id,
        recipient_user_id,
        recipient_device_id,
        receipt_type
    )
);
```

At scale, storing a separate receipt row for every message-device pair can be expensive. Alternatives include per-device delivered cursors, per-user read cursors, or compact receipt ranges. The correct choice depends on whether the product needs per-message, per-user, or per-device receipt semantics.

## 8. Message sending and delivery flow

Consider Alice sending a message to Bob.

### 8.1 Online recipient flow

1. Alice's client creates a unique `client_message_id`.
2. The client encrypts the message payload for the intended recipient device set.
3. It sends a `SEND_MESSAGE` frame through its WebSocket connection.
4. The gateway authenticates the connection and forwards the request.
5. The chat service validates that Alice is a member of the conversation and is allowed to send.
6. The service checks the idempotency key.
7. It allocates a conversation sequence number.
8. It persists the message and publishes a durable message event.
9. After the required durable write succeeds, the service acknowledges acceptance to Alice.
10. A delivery worker resolves Bob's active devices.
11. The worker sends the message to Bob's connection gateway.
12. Bob's client stores the message locally and returns a delivery acknowledgement.
13. The service records or advances Bob's delivered cursor.
14. When Bob opens the conversation, his client sends a read acknowledgement or advances its read cursor.
15. Alice receives the corresponding receipt update.

### 8.2 Sequence diagram

```mermaid
sequenceDiagram
    participant A as Alice Client
    participant G as Gateway
    participant C as Chat Service
    participant L as Durable Log / Store
    participant D as Delivery Worker
    participant B as Bob Client

    A->>G: SEND_MESSAGE(client_message_id)
    G->>C: Authenticated send request
    C->>C: Validate membership + idempotency
    C->>L: Persist message and publish event
    L-->>C: Durable acknowledgement
    C-->>G: MESSAGE_ACCEPTED
    G-->>A: MESSAGE_ACCEPTED
    L-->>D: Message event
    D->>G: Deliver to Bob's gateway
    G->>B: NEW_MESSAGE
    B-->>G: MESSAGE_DELIVERED
    G-->>D: Delivery acknowledgement
    D->>L: Persist/advance delivery state
    B->>G: READ_RECEIPT
    G->>C: Update read cursor
    C-->>A: Receipt update
```

The diagram simplifies internal routing and persistence. A production implementation should define the exact point at which a message is considered accepted and the exact durability guarantees attached to that acknowledgement.

## 9. Message ordering

Users expect messages in a conversation to appear in a consistent order.

Ordering is difficult when requests are processed by multiple servers and arrive concurrently.

### 9.1 Conversation sequence number

A practical design assigns a monotonically increasing sequence number within each conversation.

For example:

| Message | Sequence |
|---|---:|
| Hi | 101 |
| Are you free? | 102 |
| Yes | 103 |

The conversation's partition or sequencer allocates the next number. The client sorts messages using this server-defined sequence rather than relying only on device clocks.

### 9.2 Avoiding a global bottleneck

Do not use a single global counter for all messages. It would become a scalability bottleneck.

Instead:

- Partition conversations across many shards.
- Assign sequence numbers independently per conversation.
- Route all writes for a conversation through the same logical partition or sequencer.
- Use atomic conditional updates or a partition-local append mechanism.

For very high-volume conversations, a single hot partition may still be insufficient. The system may need a specialised ordering service or a relaxed ordering contract.

### 9.3 Late and out-of-order events

Clients should tolerate:

- A message arriving after a later message.
- Duplicate delivery events.
- A receipt arriving before the sender has refreshed the message list.
- Reconnection replaying previously seen messages.

The client can deduplicate by `server_message_id`, buffer short gaps in sequence numbers, and request missing ranges when necessary.

## 10. Delivery guarantees and idempotency

A distributed system cannot generally guarantee exactly-once execution across every network and service boundary. A practical design combines at-least-once delivery with idempotent processing and deduplication.

### 10.1 Why duplicates occur

Suppose Alice sends a message, but the server's acknowledgement is lost. Alice cannot tell whether the server accepted the message. If she retries, the same logical message may arrive twice.

### 10.2 Idempotency strategy

The client reuses the same `client_message_id` for every retry of the same logical send operation.

The server enforces a uniqueness constraint such as:

`sender_user_id + sender_device_id + client_message_id`

If the request is repeated, the server returns the original `server_message_id` and sequence number rather than creating a new message.

### 10.3 Retry strategy

- Retry transient failures with exponential backoff and jitter.
- Do not retry permanent validation or authorisation failures.
- Retain unsent messages in a durable local outbox.
- Use the same idempotency key across retries.
- Limit retry frequency to protect the service during outages.
- Reconcile the outbox with server state after reconnect.

## 11. Offline message delivery

A recipient may be offline, have no network connectivity, or have force-stopped the application.

The backend must retain messages until the recipient can retrieve them, subject to the product's retention and deletion policies.

### 11.1 Offline delivery flow

1. The sender's message is durably stored.
2. The delivery worker checks the recipient's active connection state.
3. If the recipient is online, the worker attempts immediate delivery.
4. If the recipient is offline, the message remains pending.
5. A push notification may be sent to alert the device.
6. When the recipient reconnects, the client sends its last acknowledged cursor.
7. The sync service returns missing messages in sequence order.
8. The client persists them locally and acknowledges progress.

### 11.2 Cursor-based synchronisation

A cursor is more scalable than asking for every message after a timestamp.

Example:

```json
{
  "type": "SYNC_REQUEST",
  "conversation_id": "conv-1001",
  "after_sequence": 8452,
  "limit": 100
}
```

The server returns messages after sequence 8452 and a new cursor. Pagination prevents a reconnecting client from requesting an unbounded history in one response.

### 11.3 Push notifications

Push notifications are a wake-up or alert mechanism, not the source of truth for message delivery.

- Use Apple Push Notification service (APNs) for Apple devices.
- Use Firebase Cloud Messaging (FCM) for supported Android devices.
- Avoid including sensitive plaintext in notification payloads.
- Treat push delivery as best-effort.
- Fetch the actual message from the authenticated messaging service after wake-up.

## 12. Group chat design

Group messaging introduces fan-out: one sender's message must reach multiple recipients.

### 12.1 Group metadata

The group service manages:

- Group ID and title.
- Members and roles.
- Join and leave events.
- Admin permissions.
- Group settings.
- Membership version.

A group message should be authorised against the relevant membership version. This avoids delivering messages to users who were not members at the time the message was accepted, according to the product's defined semantics.

### 12.2 Fan-out on write

With fan-out on write, the system creates a delivery task for each recipient when a message is sent.

Example: a group with 100 members produces up to 99 recipient delivery tasks for one message, excluding the sender's own device handling where appropriate.

**Advantages**

- Fast reads and delivery for recipients.
- Delivery work can happen asynchronously.
- Simple recipient inbox semantics.

**Disadvantages**

- High write amplification for large groups.
- Large groups can create sudden traffic spikes.
- Membership changes complicate queued delivery tasks.

### 12.3 Fan-out on read

With fan-out on read, the system stores one message in the group timeline. Each member fetches messages from the shared conversation history.

**Advantages**

- Lower write amplification.
- Better for very large groups or broadcast-like channels.
- One canonical message record.

**Disadvantages**

- More work during reads and reconnect synchronisation.
- Per-recipient delivery status is more complex.
- Unread counts and notifications need additional processing.

### 12.4 Hybrid approach

A practical architecture can use:

- Fan-out on write for small and medium groups.
- Fan-out on read for very large groups.
- Asynchronous delivery queues.
- Per-user or per-device cursors.
- Batching and rate limiting for large fan-out jobs.

The threshold should be determined through workload testing, not chosen as a universal fixed number.

## 13. Media handling

Images, videos, documents, and voice notes are much larger than text messages. They should be uploaded and downloaded through a separate media path.

### 13.1 Media upload flow

1. The client requests an upload session from the media service.
2. The service authenticates the user and checks conversation permissions.
3. It returns a short-lived, scoped upload URL or upload token.
4. The client encrypts the media locally when using end-to-end encryption.
5. The client uploads the encrypted object directly to object storage.
6. The media service validates size, type, checksum, and upload completion.
7. The client sends a chat message containing the media object reference and encryption metadata.
8. Recipients retrieve the object using an authorised download URL and decrypt it locally.

### 13.2 Media metadata example

```json
{
  "kind": "IMAGE",
  "object_id": "media-789",
  "content_type": "image/jpeg",
  "size_bytes": 524288,
  "checksum": "sha256:...",
  "encryption": {
    "algorithm": "example-algorithm",
    "key_reference": "key-material-carried-in-encrypted-message"
  }
}
```

The example is illustrative. A real end-to-end encrypted media protocol must specify authenticated encryption, nonce handling, key derivation, integrity verification, and key distribution.

### 13.3 Why object storage and CDN?

- Object storage is economical and durable for large binary objects.
- A CDN reduces download latency and origin load.
- Signed URLs or scoped tokens limit unauthorised access.
- Lifecycle policies can expire temporary or deleted media.
- Resumable uploads improve reliability on mobile networks.

The CDN must not bypass the application's authorisation and encryption model. If media is end-to-end encrypted, the CDN should distribute ciphertext, not plaintext.

## 14. End-to-end encryption and security

Security is a foundational design requirement, not an add-on.

### 14.1 Encryption in transit

Use TLS for client-to-server connections and secure service-to-service communication. Certificate validation and secure key rotation are essential.

### 14.2 End-to-end encryption

In end-to-end encryption (E2EE), message content is encrypted on the sender's device and decrypted only on authorised recipient devices.

The server routes and stores encrypted payloads but should not need access to plaintext message content.

A mature E2EE design typically requires:

- Authenticated identity and device keys.
- Key agreement and session establishment.
- Forward secrecy.
- Post-compromise security where supported.
- Secure handling of prekeys for offline recipients.
- Device addition and revocation workflows.
- Key-change notifications and safety verification.
- Secure backup design, if encrypted backups are supported.

Established, independently reviewed protocols should be preferred over inventing a cryptographic protocol. Protocol selection and implementation require specialist security review.

### 14.3 Authentication and authorisation

- Use verified registration challenges.
- Bind credentials to devices.
- Use short-lived access tokens and refresh-token rotation.
- Revoke lost or compromised devices.
- Authorise every conversation read and send operation.
- Validate group membership and role permissions.
- Apply rate limits to login, contact discovery, and message sending.

### 14.4 Privacy and metadata

E2EE protects content, but it does not automatically hide all metadata. The service may still process information such as sender/recipient routing, message timing, device connections, IP addresses, and delivery state.

Minimise metadata collection, restrict access, apply retention controls, and avoid sensitive data in logs and push notifications.

### 14.5 Abuse prevention

- Block and report controls.
- Spam and bulk-message rate limits.
- Device and account reputation signals.
- Suspicious registration detection.
- Group invitation controls.
- Automated abuse detection designed with privacy constraints.
- Human review and appeal processes where appropriate.

## 15. Presence and typing indicators

Presence and typing events are ephemeral. They do not need the same durability guarantees as chat messages.

### 15.1 Presence

A presence service tracks connection leases and last activity.

Possible states:

- Online.
- Offline.
- Recently active, if the product exposes that state.
- Unknown.

Presence should be treated as approximate. A mobile device can lose connectivity without sending a clean disconnect event.

### 15.2 Typing indicators

Typing events can be sent over the active connection and broadcast to the other conversation participants.

Example:

```json
{
  "type": "TYPING",
  "conversation_id": "conv-1001",
  "user_id": "user-101",
  "state": "STARTED"
}
```

Typing events should be:

- Throttled.
- Short-lived.
- Dropped when stale.
- Excluded from durable message history.
- Subject to privacy settings.

## 16. Multi-device synchronisation

A user may have a phone, desktop, and web session active at the same time.

The system must distinguish between a user and their individual devices.

### 16.1 Device model

Each device has:

- A unique device ID.
- Its own authentication credentials.
- Its own cryptographic identity and session state.
- A push token, where applicable.
- A sync cursor.
- A revocation status.

### 16.2 Synchronisation strategy

- Deliver incoming messages to all authorised devices according to product policy.
- Track delivery and read state at the appropriate user or device level.
- Synchronise sent messages to the user's other devices.
- Use per-device cursors to recover after reconnect.
- Revoke access promptly when a device is removed.
- Handle key changes and membership updates safely.

The product must define whether a read on one device marks the message read on all devices. That is a product-level semantic decision with data-model implications.

## 17. Storage and partitioning strategy

A chat platform has several different data access patterns. One database is unlikely to be optimal for all of them.

| Data | Possible storage | Access pattern |
|---|---|---|
| Users and devices | Relational or distributed key-value store | Lookup by user/device ID |
| Conversation metadata | Relational or distributed key-value store | Lookup by conversation ID |
| Group membership | Relational or distributed key-value store | Lookup members by group |
| Message history | Wide-column / NoSQL store or partitioned relational store | Read by conversation and sequence |
| Message events | Durable streaming log | Ordered event processing within a partition |
| Presence | In-memory distributed store | Fast, expiring key lookup |
| Media | Object storage | Large binary object retrieval |
| Search index | Search engine, if supported | Search over permitted content |

### 17.1 Partition key

A common message-store key is:

`partition_key = conversation_id`

and a clustering or sort key is:

`conversation_sequence`

This supports efficient chronological retrieval for a conversation.

### 17.2 Hot partition problem

A highly active group may generate far more traffic than an average conversation. If all its messages map to one storage partition, it can become a hot spot.

Potential mitigations:

- Partition by conversation and time bucket.
- Split very large conversations into sub-partitions while preserving a logical sequence.
- Use a dedicated sequencer for ordering.
- Apply admission control and per-conversation rate limits.
- Move unusually large groups to a different fan-out strategy.

These techniques add complexity and should be introduced only when measurements show the need.

## 18. Reliability, consistency, and failure handling

### 18.1 Durable acceptance

The server should not return `MESSAGE_ACCEPTED` until the message has been persisted according to the agreed durability policy. If the service uses a durable event log as the acceptance boundary, the design must ensure that downstream consumers can recover and that the message is not lost between persistence and event publication.

### 18.2 Transactional outbox pattern

If message metadata is stored in one database and an event is published to a separate broker, a failure can occur between the database write and event publication.

The transactional outbox pattern addresses this:

1. Write the message record and an outbox event in the same database transaction.
2. A publisher reads pending outbox rows.
3. It publishes events to the durable message log.
4. It marks events as published.
5. Consumers deduplicate events by stable event ID.

This avoids the classic dual-write problem, although it still requires retry and deduplication logic.

### 18.3 Failure scenarios

| Failure | Expected behaviour |
|---|---|
| Client loses network | Keep message in local outbox; retry after reconnect |
| Gateway crashes | Client reconnects to another gateway and resumes from cursor |
| Chat service instance fails | Load balancer routes to healthy instances; retries use idempotency key |
| Message broker unavailable | Persist to durable outbox or reject acceptance safely; do not silently acknowledge lost work |
| Recipient offline | Retain message and deliver on reconnect |
| Push provider unavailable | Message remains available through normal sync |
| Database replica lag | Read from a sufficiently consistent source or tolerate a documented delay |
| Duplicate event | Consumer deduplicates using stable event/message ID |
| Region outage | Fail over according to the data replication and recovery strategy |

### 18.4 Consistency model

Not every feature requires strong consistency.

- Message sequence allocation: strong ordering within a conversation.
- Message acceptance: durable acknowledgement.
- Group membership and permissions: sufficiently strong consistency to prevent unauthorised delivery.
- Presence: eventual consistency is acceptable.
- Typing indicators: best-effort.
- Read receipts: eventual consistency is usually acceptable.
- Conversation list previews: asynchronous updates may be acceptable.

This selective approach avoids paying the cost of strong consistency for ephemeral or derived data.

## 19. Scalability strategy

### 19.1 Horizontal scaling

Scale each workload independently:

- Connection gateways by active connection count and network throughput.
- Chat services by request rate and CPU.
- Delivery workers by queue lag and delivery throughput.
- Presence services by connection churn and key operations.
- Media services by upload/download bandwidth.
- Storage by partition count and capacity.

### 19.2 Partitioned message processing

Partition message events by `conversation_id` so that events for a conversation are processed in a consistent order by the same logical stream partition. A broker's ordering guarantee is generally scoped to a partition, not the entire system.

### 19.3 Backpressure

When consumers cannot keep up:

- Monitor queue lag.
- Limit per-client send rates.
- Prioritise durable chat messages over ephemeral events.
- Batch storage writes where safe.
- Scale workers based on lag and processing time.
- Reject or defer non-essential work rather than allowing unbounded memory growth.

### 19.4 Regional architecture

A global deployment can route users to nearby regions while keeping conversation ownership and ordering well defined.

Possible strategies:

- Assign each conversation a home region.
- Route writes to the home region.
- Replicate data asynchronously to disaster-recovery regions.
- Keep connection gateways close to users and route internally to the conversation owner.
- Define explicit recovery point objective (RPO) and recovery time objective (RTO).

Active-active writes across regions are more complex because they require conflict resolution and ordering semantics. A single logical writer per conversation is often simpler, even if the system is globally distributed.

## 20. Observability and operational metrics

A chat platform needs end-to-end visibility across client, gateway, service, broker, storage, and recipient delivery.

### 20.1 Key metrics

| Area | Metrics |
|---|---|
| Connections | Active connections, reconnect rate, connection failures |
| Messaging | Send requests/sec, accepted messages/sec, validation failures |
| Latency | Send acknowledgement latency, online delivery latency, sync latency |
| Reliability | Duplicate rate, failed delivery attempts, retry rate |
| Broker | Consumer lag, partition skew, publish failures |
| Storage | Read/write latency, throttling, replication lag, hot partitions |
| Media | Upload success, download latency, CDN cache hit ratio |
| Push | Provider response rate, invalid token rate |
| Product | Message delivery success, sync completion, crash-free sessions |

### 20.2 Distributed tracing

Propagate a trace or correlation ID across:

`Client -> Gateway -> Chat Service -> Durable Log -> Delivery Worker -> Recipient Gateway`

Do not put message plaintext, cryptographic keys, phone numbers, or other sensitive content in traces or logs.

### 20.3 Service-level objectives

Illustrative objectives might include:

- 99.9% or higher monthly availability for message submission.
- A p95 online delivery latency below a product-defined target under normal load.
- A defined maximum recovery time for regional failures.
- A bounded message-loss risk consistent with the durability design.

SLOs should be chosen from product expectations and measured in production; they should not be presented as guaranteed performance without evidence.

## 21. Important design trade-offs

| Decision | Option A | Option B | Trade-off |
|---|---|---|---|
| Client transport | HTTP polling | WebSocket | Polling is simpler but adds latency and overhead; WebSocket supports server push |
| Group delivery | Fan-out on write | Fan-out on read | Write fan-out improves reads but increases writes; read fan-out reduces writes but increases read work |
| Message storage | Relational database | Distributed NoSQL / wide-column | Relational systems offer rich transactions; distributed stores can scale high-volume partitioned access |
| Ordering | Global sequence | Per-conversation sequence | Global ordering is a bottleneck; per-conversation ordering scales better |
| Delivery | At-most-once | At-least-once + deduplication | At-least-once is more resilient but requires idempotent consumers |
| Presence | Durable database | Expiring in-memory state | Presence is ephemeral and usually does not need durable storage |
| Media | Database BLOBs | Object storage + CDN | Object storage is better suited to large media objects |
| Regional writes | Multi-region active-active | Conversation home region | Active-active improves locality but complicates ordering and conflict resolution |

## 22. Common pitfalls

1. **Using HTTP polling for every new message:** this increases network overhead and adds unnecessary latency.
2. **Acknowledging before durable persistence:** a server crash can lose a message that the sender believes was accepted.
3. **Assuming exactly-once delivery:** network retries and consumer restarts make duplicates inevitable unless operations are idempotent.
4. **Using device timestamps for ordering:** clocks drift and requests can arrive out of order.
5. **Storing media in the message database:** large binary objects increase storage and backup costs and can harm database performance.
6. **Treating push notifications as message delivery:** push is best-effort; the durable message store and sync protocol remain authoritative.
7. **Ignoring large-group fan-out:** one message can create a large burst of delivery work.
8. **Using one global message sequence:** it creates a central bottleneck.
9. **Treating online presence as perfectly accurate:** mobile connectivity is intermittent.
10. **Building custom cryptography:** cryptographic protocol design requires specialist expertise and independent review.
11. **Logging sensitive payloads:** observability must not undermine privacy.
12. **Ignoring slow clients:** gateways need backpressure and bounded queues.

## 23. Possible technology choices

Technology selection should follow the required workload, team expertise, operational model, and cloud environment. One plausible implementation could use:

| Layer | Example technologies |
|---|---|
| Mobile clients | Native Android / iOS or cross-platform framework |
| Web client | React or another web framework |
| Client-server transport | WebSocket over TLS |
| API services | Java with Spring Boot, Go, or another suitable backend stack |
| Connection gateways | Netty-based service, Go, or specialised WebSocket infrastructure |
| Event streaming | Apache Kafka or a managed equivalent |
| Message store | Cassandra, ScyllaDB, DynamoDB, or a carefully partitioned relational store |
| Metadata | PostgreSQL, MySQL, or distributed relational database |
| Presence/cache | Redis or another in-memory distributed store |
| Media | S3-compatible object storage |
| Content delivery | CDN |
| Push | APNs and FCM |
| Observability | OpenTelemetry with metrics, logs, and tracing backends |
| Deployment | Kubernetes or managed container services |

These are examples, not mandatory choices. For example, Kafka is useful for durable event streaming, but it does not replace the message-history database or the connection gateway.

## 24. Security and privacy review checklist

Before production launch, verify:

- [ ] Every client connection is encrypted and authenticated.
- [ ] Device identity and revocation are supported.
- [ ] Every conversation operation checks membership and permissions.
- [ ] Message payloads use a reviewed end-to-end encryption protocol where E2EE is a product requirement.
- [ ] Key changes and new-device events are handled safely.
- [ ] Media upload/download URLs are scoped and short-lived.
- [ ] Media is validated and malware-scanned where compatible with the encryption model and product requirements.
- [ ] Rate limits protect authentication, discovery, messaging, and group operations.
- [ ] Sensitive data is excluded from logs, traces, and push payloads.
- [ ] Data retention, deletion, backups, and legal requirements are documented.
- [ ] Abuse reporting and account recovery have defined workflows.
- [ ] Security testing includes threat modelling, penetration testing, and dependency review.

## 25. Interview discussion: how to explain the design

A clear system-design interview answer can follow this sequence:

1. Clarify scope: one-to-one chat, groups, media, receipts, offline support, and multi-device.
2. State scale assumptions and estimate peak message throughput and concurrent connections.
3. Draw the high-level architecture: clients, gateways, chat service, durable log, message store, delivery workers, push, and media storage.
4. Explain the send path and identify the durable acknowledgement point.
5. Explain offline delivery with a local outbox, server-side retention, and cursor-based sync.
6. Explain idempotency, ordering, and duplicate handling.
7. Explain group fan-out and the hybrid strategy for large groups.
8. Explain E2EE, device identity, authorisation, and privacy.
9. Discuss partitioning, hot conversations, regional deployment, and failure recovery.
10. Finish with trade-offs, SLOs, and operational metrics.

### Likely follow-up questions

**Q1. Why use WebSocket instead of REST polling?**

WebSocket maintains a persistent bidirectional connection, allowing the server to push messages immediately. REST remains useful for operations such as authentication, history pagination, and media upload-session creation.

**Q2. How do you ensure a message is not lost?**

Persist the message to a durable store or durable log before acknowledging acceptance. Use an outbox or equivalent atomic publication strategy, retries, replication, and recovery procedures.

**Q3. How do you prevent duplicate messages?**

The client generates a stable idempotency key and reuses it on retries. The server enforces uniqueness and returns the original message identity for duplicate submissions.

**Q4. How do you deliver a message to an offline user?**

Retain the message durably, optionally send a push notification, and deliver the missing message range when the client reconnects using its last acknowledged cursor.

**Q5. How do you maintain message order?**

Assign a monotonically increasing sequence per conversation and route writes for that conversation through a logical sequencer or partition. Do not depend on client timestamps.

**Q6. How do you support a group with hundreds of thousands of members?**

Avoid blindly creating a synchronous delivery operation for every member. Store the canonical group message once, use asynchronous fan-out or fan-out on read, batch work, and apply backpressure. The exact strategy depends on group size and product semantics.

**Q7. How do you handle multiple devices?**

Maintain device-level identity, credentials, key material, connection state, and sync cursors. Deliver and synchronise according to explicit user-level and device-level receipt semantics.

**Q8. Can the server read messages when E2EE is enabled?**

In a correctly designed E2EE system, the server routes encrypted payloads but does not possess the keys required to decrypt message content. It may still process routing and delivery metadata.

**Q9. Why not store images and videos in the message database?**

Media objects are large and have different access patterns from message metadata. Object storage and a CDN provide more suitable durability, scalability, and distribution characteristics.

**Q10. What happens if the message broker is unavailable?**

The service must not silently acknowledge work that has not been durably recorded. It can persist to a transactional outbox and publish later, or reject/defer the request with a retryable error, depending on the architecture.

## 26. Final architecture summary

A scalable WhatsApp-like system can be built around the following principles:

- Use persistent WebSocket connections for real-time message exchange.
- Separate connection management from message processing.
- Persist messages durably before acknowledging acceptance.
- Use per-conversation ordering rather than a global sequence.
- Combine at-least-once delivery with idempotency and deduplication.
- Support offline users through durable storage and cursor-based synchronisation.
- Use hybrid fan-out strategies for group messaging.
- Store media in object storage and distribute it through a CDN.
- Treat presence and typing as ephemeral events.
- Design multi-device identity and synchronisation explicitly.
- Use reviewed end-to-end encryption protocols and strong device authorisation.
- Scale gateways, workers, storage, and media independently.
- Define clear consistency semantics, SLOs, recovery objectives, and operational metrics.

The central design principle is to separate **message acceptance, durable storage, recipient delivery, and user acknowledgement**. Treating these as distinct stages makes the system easier to scale, recover, observe, and secure.

---

## Conclusion

A real-time chat application is much more than a WebSocket server connected to a database. It is a distributed messaging platform that must coordinate persistent connections, durable event processing, ordered conversation history, offline synchronisation, group fan-out, media distribution, device identity, and end-to-end security.

The strongest design is not the one with the largest number of technologies. It is the one that makes its guarantees explicit, chooses storage and delivery strategies based on access patterns, and handles retries and failures as normal operating conditions.
