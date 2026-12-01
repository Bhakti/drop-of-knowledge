# System Design: Design a URL Shortener (TinyURL) -- Complete Architecture Deep Dive

**System Design · Distributed Systems · Microservices · Database
Architecture · Scalability**

## 1. Introduction

A URL shortener converts long URLs into shorter, unique URLs that
redirect users to their original destinations.

**Original URL:**

``` text
https://www.example.com/products/electronics/smartphones/apple/iphone-17-pro-max?campaign=winter-sale&source=email&region=india
```

**Shortened URL:**

``` text
https://tinyurl.com/aB91xZ2
```

When a user accesses the shortened URL, the service identifies the
corresponding original URL and redirects the user to it.

Popular examples include TinyURL, Bitly and Rebrandly.

Building a production-grade URL shortener introduces several
distributed-systems challenges:

1.  Generating unique short identifiers at scale.
2.  Handling millions of redirection requests.
3.  Minimising redirect latency.
4.  Ensuring high availability.
5.  Managing distributed caching.
6.  Preventing duplicate identifier generation.
7.  Handling malicious URLs and abuse.
8.  Supporting analytics and expiration policies.

**The central architectural challenge:** URL creation is relatively
write-intensive, but URL redirection is significantly more
read-intensive. The architecture must optimise for extremely fast reads
while maintaining reliable writes.

## 2. Problem Statement

Design a globally accessible URL-shortening platform that:

-   Accepts a long URL from a user.
-   Generates a unique short URL.
-   Stores the mapping between short and original URLs.
-   Redirects users to the original URL when they access the shortened
    URL.
-   Supports high-volume traffic.
-   Provides analytics on URL usage.
-   Supports expiration and optional custom aliases.

The system should scale horizontally and remain available during
infrastructure failures.

## 3. Functional Requirements

Functional requirements describe what the system must do.

  ID    Requirement          Description
  ----- -------------------- ---------------------------------------------
  FR1   Create short URL     Convert long URL into a short URL
  FR2   Redirect             Redirect short URL to original URL
  FR3   Custom alias         Allow users to specify a custom short code
  FR4   Expiration           Support configurable URL expiry
  FR5   Analytics            Track clicks, location, device and referrer
  FR6   URL management       Allow users to deactivate or delete URLs
  FR7   Duplicate handling   Handle repeated requests for the same URL
  FR8   Validation           Validate URL format and permitted schemes

## 4. Non-Functional Requirements

Non-functional requirements determine the quality attributes of the
system.

  -----------------------------------------------------------------------
  Attribute                           Target
  ----------------------------------- -----------------------------------
  Availability                        99.99% target

  Redirect latency                    P95 below 100 ms

  Scalability                         Millions of URLs and high-volume
                                      redirects

  Durability                          No acknowledged URL mapping should
                                      be lost

  Consistency                         Strong consistency for URL creation
                                      and identifier uniqueness

  Read performance                    Low-latency lookup

  Security                            Prevent malicious URLs and abuse

  Fault tolerance                     No single point of failure

  Maintainability                     Independently scalable services
  -----------------------------------------------------------------------

These are design targets, not measured performance claims.

### Important architectural observation

The redirect operation is the most performance-sensitive operation.

If URL creation takes 200 ms, the user may barely notice it. However, if
every redirect takes 500 ms, the platform's user experience deteriorates
significantly.

Therefore, we should optimise the architecture around the redirect path.

## 5. Capacity Estimation and Traffic Calculation

Before designing the architecture, estimate the expected workload.

Assume the following hypothetical business requirements:

  Parameter                     Assumption
  --------------------------- ------------
  New URLs created per day      10 million
  Redirect requests per day      1 billion
  Average original URL size      500 bytes
  Metadata per URL               200 bytes
  Retention                        5 years
  Peak traffic multiplier               3x

### 5.1 Write traffic

10 million URLs per day.

\[ QPS\_{write}=`\frac{10,000,000}{86,400}`{=tex} \]

\[ QPS\_{write}`\approx116`{=tex} \]

Average write traffic is approximately 116 requests per second.

### 5.2 Read traffic

1 billion redirects per day.

\[ QPS\_{read}=`\frac{1,000,000,000}{86,400}`{=tex} \]

\[ QPS\_{read}`\approx11`{=tex},574 \]

Average read traffic is approximately 11,574 requests per second.

Assuming a peak multiplier of 3:

\[ Peak QPS`\approx34`{=tex},722 \]

We should therefore design the system to handle approximately 35,000
redirect requests per second.

### 5.3 Read-to-write ratio

\[ Ratio=`\frac{1,000,000,000}{10,000,000}`{=tex}=100:1 \]

This is a read-heavy system.

**Architectural implication:** Use distributed caching, horizontally
scalable read services and a highly available key-value data store.

### 5.4 Storage estimation

URLs created over five years:

\[ 10M `\times 365`{=tex} `\times 5`{=tex}=18.25B \]

Assuming 700 bytes per mapping:

\[ Storage=18.25B `\times 700`{=tex} \]

\[ Storage=12.775TB \]

This is raw logical storage, excluding indexes, replicas, backups and
operational overhead.

With three replicas, the basic replicated storage requirement would be
approximately 38.3 TB.

All calculations use decimal units and illustrative assumptions.

## 6. High-Level Architecture

We will use a microservices-based architecture with an API Gateway, URL
service, distributed cache, distributed database and asynchronous
analytics pipeline.

### Architecture components

  Component               Responsibility
  ----------------------- -----------------------------------------------
  DNS                     Resolves the TinyURL domain
  CDN / Edge              Handles edge caching and traffic distribution
  Load Balancer           Distributes incoming requests
  API Gateway             Routing, authentication, throttling
  URL Creation Service    Creates short URL mappings
  Redirect Service        Resolves short codes and redirects
  ID Generation Service   Generates unique identifiers
  Redis                   Caches frequently accessed mappings
  NoSQL Database          Persists URL mappings
  Kafka                   Publishes click and analytics events
  Analytics Service       Processes usage information
  Monitoring              Tracks latency, availability and errors

### 6.1 Request flow

The system has two primary flows.

**Flow A: URL creation**

1.  Client sends a long URL.
2.  API Gateway validates the request.
3.  URL Creation Service validates URL format and business rules.
4.  ID Generation Service generates a unique identifier.
5.  The identifier is encoded into a Base62 short code.
6.  The URL mapping is persisted in the database.
7.  Cache may be pre-populated.
8.  The service returns the shortened URL.

**Flow B: URL redirection**

1.  User accesses the shortened URL.
2.  Request reaches the Redirect Service.
3.  Service extracts the short code.
4.  It checks Redis for the mapping.
5.  On a cache miss, it retrieves the mapping from the database.
6.  It checks expiry and active status.
7.  It publishes an analytics event asynchronously.
8.  It returns an HTTP redirect to the original URL.

The redirect path should not wait for analytics processing.

## 7. Detailed Component Design

### 7.1 API Gateway

The API Gateway acts as the entry point for all client requests.

Responsibilities:

-   Request routing.
-   Authentication and authorisation.
-   Rate limiting.
-   Request validation.
-   API versioning.
-   Traffic throttling.
-   Request correlation IDs.
-   Security policy enforcement.

Example routes:

``` http
POST /api/v1/urls
GET  /{shortCode}
GET  /api/v1/urls/{shortCode}/analytics
DELETE /api/v1/urls/{shortCode}
```

The Gateway should distinguish between public redirect traffic and
authenticated URL management APIs.

### 7.2 URL Creation Service

This service is responsible for creating and managing URL mappings.

Responsibilities:

1.  Validate incoming URLs.
2.  Check custom alias availability.
3.  Request a unique identifier.
4.  Generate a Base62 short code.
5.  Persist the mapping.
6.  Return the shortened URL.

The service should be stateless so that multiple instances can run
behind a load balancer.

### 7.3 ID Generation Service

This is one of the most important components in the design. We need to
generate a unique identifier for every shortened URL.

#### Approach 1: Random string generation

Generate a random six- or seven-character alphanumeric string.

``` text
aB91xZ2
kP29LmQ
```

Advantages:

-   Simple implementation.
-   No central ID allocation service.
-   Easy to distribute.

Disadvantages:

-   Collision probability increases as the identifier space fills.
-   Requires collision detection and retry.
-   Random generation can create database contention.

For six Base62 characters:

\[ 62\^6 = 56,800,235,584 \]

This provides approximately 56.8 billion possible identifiers.

#### Approach 2: Auto-increment database ID

Generate an incremental numeric identifier:

``` text
100001
100002
100003
100004
```

Convert this number into Base62.

Advantages:

-   Guaranteed uniqueness when generated by a correctly configured
    single sequence.
-   Simple implementation.
-   Easy mapping.

Disadvantages:

-   A central database sequence may become a bottleneck.
-   Sequential IDs expose approximate creation volume.
-   Distributed allocation requires additional design.

#### Approach 3: Distributed ID generation using Snowflake-style IDs

Use a distributed ID generator inspired by Twitter Snowflake.

A typical 64-bit identifier contains:

  Field       Purpose
  ----------- ------------------------------------------------
  Timestamp   Time-based component
  Worker ID   Identifies the generating node
  Sequence    Distinguishes IDs generated within a time unit

Conceptual structure:

``` text
+----------------+------------+----------+
| Timestamp      | Worker ID  | Sequence |
+----------------+------------+----------+
```

Advantages:

-   Distributed generation.
-   No central database dependency for every ID.
-   Very high throughput.
-   Uniqueness when worker IDs, clocks and sequences are managed
    correctly.

Disadvantages:

-   Clock synchronisation and clock rollback handling.
-   Worker ID allocation complexity.
-   Sequential patterns can reveal information.

**Recommended approach:** For a large-scale URL shortener, use a
distributed ID generator with worker-specific identifiers and Base62
encoding. This separates ID generation from the database write path and
enables horizontal scaling.

### 7.4 Base62 Encoding

Base62 encoding converts a numeric identifier into a compact
alphanumeric string.

The character set consists of:

``` text
0123456789
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
```

Total characters: 62.

For example:

``` text
Numeric ID: 125789
Base62:     W7Z
```

The exact output depends on the encoding implementation.

  Length     Possible combinations
  -------- -----------------------
  5                    916 million
  6                   56.8 billion
  7                  3.52 trillion
  8                   218 trillion

For 18.25 billion URLs, a seven-character code provides sufficient
theoretical capacity.

However, Base62 is an encoding mechanism, not encryption. Users should
not be able to infer sensitive information from an identifier.

### 7.5 Redirect Service

The Redirect Service is the most critical component from a performance
perspective.

Its main responsibility is to resolve a short code into its original
URL.

Pseudo-code:

``` java
public RedirectResponse redirect(String shortCode) {

    // 1. Check distributed cache
    UrlMapping mapping = redis.get(shortCode);

    // 2. Cache miss - fetch from database
    if (mapping == null) {
        mapping = repository.findByShortCode(shortCode);
    }

    // 3. Validate existence
    if (mapping == null) {
        throw new UrlNotFoundException();
    }

    // 4. Validate expiry
    if (mapping.isExpired()) {
        throw new UrlExpiredException();
    }

    // 5. Validate status
    if (!mapping.isActive()) {
        throw new UrlDisabledException();
    }

    // 6. Publish analytics asynchronously
    analyticsProducer.publish(mapping);

    // 7. Return redirect
    return new RedirectResponse(
        302,
        mapping.getOriginalUrl()
    );
}
```

In production, also handle cache failures, database timeouts, negative
caching and asynchronous event publishing failures.

Analytics publishing should be non-blocking and should not compromise
the redirect response.

### 7.6 HTTP Redirect: 301 vs 302 vs 307

  -----------------------------------------------------------------------
  Status code             Behaviour               Consideration
  ----------------------- ----------------------- -----------------------
  301                     Permanent redirect      Browsers and
                                                  intermediaries may
                                                  cache it

  302                     Temporary redirect      Useful when
                                                  destinations may change

  307                     Temporary redirect      More appropriate when
                          preserving HTTP method  method preservation is
                                                  required
  -----------------------------------------------------------------------

**Recommendation:** Use HTTP 302 for the default URL shortener
implementation.

Why?

-   Destination URLs may be updated.
-   Analytics and tracking requirements may evolve.
-   Redirect behaviour remains under application control.
-   Browser caching is less likely to interfere with destination
    changes.

If destinations are immutable and permanent, 301 can be considered.

## 8. Database Design

The primary data requirement is a fast lookup using a short code. This
is fundamentally a key-value access pattern.

### 8.1 Database selection

  -----------------------------------------------------------------------
  Database                Suitability             Reason
  ----------------------- ----------------------- -----------------------
  PostgreSQL              Good                    Strong consistency,
                                                  transactions and
                                                  indexing

  MySQL                   Good                    Relational storage and
                                                  indexed lookups

  DynamoDB                Excellent               Distributed key-value
                                                  access and horizontal
                                                  scaling

  Cassandra               Good                    High write throughput
                                                  and distributed storage

  MongoDB                 Good                    Flexible document model
  -----------------------------------------------------------------------

**Recommended design:** Use a distributed key-value database such as
DynamoDB for the URL mapping store, with Redis as the caching layer. For
a self-managed architecture, Cassandra is another suitable option.

### 8.2 Data model

A URL mapping record could look like this:

``` json
{
  "shortCode": "aB91xZ2",
  "originalUrl": "https://example.com/products/123",
  "createdAt": "2026-11-16T10:00:00Z",
  "expiresAt": "2027-11-16T10:00:00Z",
  "createdBy": "user123",
  "status": "ACTIVE",
  "redirectType": 302,
  "customAlias": false
}
```

### 8.3 Primary key design

``` text
Table: URL_MAPPING

Partition Key: shortCode

Attributes:
- originalUrl
- createdAt
- expiresAt
- status
- createdBy
- redirectType
```

Example:

  shortCode   originalUrl             status
  ----------- ----------------------- --------
  aB91xZ2     example.com/product/1   ACTIVE
  kP29LmQ     example.com/product/2   ACTIVE
  xT72Qw9     example.com/product/3   ACTIVE

The primary lookup operation becomes:

``` sql
SELECT originalUrl, expiresAt, status
FROM URL_MAPPING
WHERE shortCode = 'aB91xZ2';
```

The actual query mechanism depends on the selected database.

### 8.4 Why NoSQL?

The primary access pattern is:

``` text
shortCode → originalURL
```

We do not need complex joins for the redirect operation.

NoSQL offers:

-   Horizontal partitioning.
-   High-throughput key lookups.
-   Flexible scaling.
-   Distributed replication.
-   Predictable access patterns.

A relational database remains a valid alternative, especially for a
smaller platform or one requiring extensive transactional URL
management.

The technology decision should be driven by expected workload and
operational capabilities rather than simply choosing NoSQL because the
system is large.

## 9. Caching Strategy -- Redis

Since the system is read-heavy, caching is essential.

Without caching, every redirect request would access the primary
database. At approximately 35,000 peak requests per second, this can put
substantial pressure on the database.

Introduce Redis as a distributed caching layer.

### 9.1 Cache-aside pattern

The Redirect Service follows the cache-aside pattern.

**Cache hit:**

``` text
Client
  |
  v
Redirect Service
  |
  v
Redis
  |
  v
Original URL
  |
  v
HTTP 302
```

**Cache miss:**

``` text
Client
  |
  v
Redirect Service
  |
  v
Redis
  |
  | Cache Miss
  v
Database
  |
  v
Original URL
  |
  v
Update Redis
  |
  v
HTTP 302
```

### 9.2 Cache configuration

``` text
Key: url:aB91xZ2

Value:
{
  "originalUrl": "https://example.com",
  "status": "ACTIVE",
  "expiresAt": "2027-11-16T10:00:00Z"
}

TTL: Based on URL expiry and cache policy
```

The cache TTL must not extend beyond the URL's remaining validity.

### 9.3 Cache eviction

Use an appropriate Redis eviction policy, such as:

-   allkeys-lru
-   allkeys-lfu
-   volatile-lru

For a URL shortener, LFU (Least Frequently Used) can be useful because
popular URLs are more likely to be requested repeatedly.

### 9.4 Cache stampede problem

Imagine a highly popular URL whose cache entry expires. Thousands of
requests arrive simultaneously. All requests observe a cache miss and
query the database.

This is known as a cache stampede.

Solutions:

1.  Use distributed locking or request coalescing.
2.  Refresh popular cache entries before expiry.
3.  Apply TTL jitter.
4.  Use stale-while-revalidate where appropriate.
5.  Use local in-memory caching for frequently accessed entries.

### 9.5 Cache consistency

When a URL is updated or deactivated:

1.  Update the persistent database.
2.  Invalidate the Redis entry.
3.  Ensure the next lookup fetches the updated mapping.

For stronger control, use versioned cache entries and reliable
invalidation events.

The database remains the source of truth.

## 10. Handling Distributed Systems Challenges

A production-grade URL shortener must handle failures and concurrency,
not just normal request processing.

### 10.1 Preventing duplicate short codes

Two requests must never generate the same short code for different URLs.

Recommended approach:

-   Generate globally unique distributed IDs.
-   Convert them using Base62.
-   Enforce uniqueness through the database primary key.
-   Retry on conditional-write conflicts.

For custom aliases, use conditional database writes to ensure that an
alias can only be claimed once.

Example:

``` text
Request A → alias = offers2026
Request B → alias = offers2026

Request A → SUCCESS
Request B → CONFLICT (HTTP 409)
```

### 10.2 Handling concurrent requests

Consider two users trying to create the same custom alias
simultaneously.

A simple check-then-insert approach is unsafe:

``` text
Request A: Check alias → Available
Request B: Check alias → Available
Request A: Insert alias → Success
Request B: Insert alias → Duplicate
```

The correct approach is to use an atomic conditional insert at the
database level. This prevents race conditions.

### 10.3 Database partitioning

As the number of mappings grows, a single database partition may become
insufficient.

Partition the data using the short code as the partition key.

Conceptually:

``` text
Shard 1 → shortCode hash range A
Shard 2 → shortCode hash range B
Shard 3 → shortCode hash range C
Shard 4 → shortCode hash range D
```

In practice, use consistent hashing or the database's native
partitioning mechanism.

Advantages:

-   Horizontal scalability.
-   Distributed storage.
-   Parallel read processing.
-   Reduced load on individual partitions.

Avoid partitioning by creation date because the redirect operation is
based on short code, not creation time.

### 10.4 Hot partitions

A popular short URL may receive a disproportionately high number of
requests. This can overload a particular database partition.

Mitigation strategies:

-   Cache popular mappings in Redis.
-   Use CDN caching for suitable public redirects.
-   Replicate read traffic.
-   Apply request coalescing.
-   Use rate limiting for abusive clients.

### 10.5 Handling database failure

What happens if the primary database becomes unavailable?

Possible strategies:

1.  Use multi-zone database replication.
2.  Configure automatic failover.
3.  Maintain Redis as a temporary read-serving layer.
4.  Retry transient failures with bounded exponential backoff.
5.  Use circuit breakers to prevent cascading failures.

If Redis contains the requested mapping, redirects may continue during a
database outage. However, cache misses cannot be safely resolved without
access to the persistent database. The system must return a controlled
service-unavailable response rather than redirecting to an unknown
destination.

### 10.6 Handling Redis failure

If Redis becomes unavailable:

-   Redirect Service falls back to the database.
-   Database connection pools must be protected.
-   Request concurrency should be limited.
-   Circuit breakers and load shedding should be enabled.

This fallback must be capacity-tested. Otherwise, a cache outage could
overload the database.

## 11. Analytics Architecture -- Event-Driven Design

Analytics should not be calculated synchronously as part of the redirect
request.

Imagine every redirect request also performs:

-   A database update.
-   A geographic lookup.
-   A device classification.
-   An analytics aggregation.
-   A reporting database write.

This would significantly increase redirect latency.

Instead, use asynchronous event processing.

### 11.1 Event flow

``` text
User Click
    |
    v
Redirect Service
    |
    +------------------> HTTP 302 Redirect
    |
    v
Analytics Event Producer
    |
    v
Kafka Topic: url-click-events
    |
    +--------------------+
    |                    |
    v                    v
Analytics Consumer   Fraud Detection
    |                    |
    v                    v
Click Aggregation    Abuse Monitoring
    |
    v
Analytics Database
    |
    v
Dashboard / Reports
```

### 11.2 Sample analytics event

``` json
{
  "eventId": "evt-12345",
  "shortCode": "aB91xZ2",
  "eventType": "URL_CLICK",
  "timestamp": "2026-11-16T10:30:00Z",
  "country": "IN",
  "device": "MOBILE",
  "referrer": "google.com"
}
```

### 11.3 Why Kafka?

Kafka provides:

-   High-throughput event streaming.
-   Decoupling between redirect and analytics.
-   Independent consumer scaling.
-   Event replay.
-   Partition-based parallel processing.
-   Fault tolerance through replication.

### 11.4 Handling duplicate analytics events

Kafka-based consumers may process events more than once.

To avoid double counting:

-   Assign a unique event ID.
-   Make consumers idempotent.
-   Maintain processed-event state or deduplication windows.
-   Use appropriate aggregation semantics.

Do not assume that Kafka alone guarantees exactly-once business outcomes
across the entire system.

### 11.5 What if Kafka is unavailable?

The redirect should still work.

Options include:

-   Bounded local buffering.
-   Durable asynchronous event queues.
-   A transactional outbox where event durability is essential.
-   Controlled dropping or sampling of non-critical analytics under
    severe pressure.

The right choice depends on whether click analytics are best-effort or
financially/commercially critical.

## 12. API Design

Let's define the key REST APIs.

### 12.1 Create short URL

**Endpoint**

``` http
POST /api/v1/urls
```

Request:

``` json
{
  "originalUrl": "https://example.com/products/123",
  "customAlias": "product123",
  "expiryDays": 365
}
```

Response:

``` json
{
  "shortCode": "product123",
  "shortUrl": "https://tinyurl.com/product123",
  "originalUrl": "https://example.com/products/123",
  "expiresAt": "2027-11-16T10:00:00Z"
}
```

HTTP status: `201 Created`

### 12.2 Redirect URL

**Endpoint**

``` http
GET /{shortCode}
```

Example:

``` http
GET /aB91xZ2
```

Response:

``` http
HTTP/1.1 302 Found
Location: https://example.com/products/123
```

### 12.3 Retrieve analytics

**Endpoint**

``` http
GET /api/v1/urls/{shortCode}/analytics
```

Response:

``` json
{
  "shortCode": "aB91xZ2",
  "totalClicks": 125000,
  "uniqueVisitors": 98000,
  "topCountries": {
    "IN": 45000,
    "US": 32000
  },
  "devices": {
    "MOBILE": 70000,
    "DESKTOP": 55000
  }
}
```

### 12.4 Deactivate URL

**Endpoint**

``` http
DELETE /api/v1/urls/{shortCode}
```

Response:

``` http
HTTP/1.1 204 No Content
```

The implementation can use a soft-delete or inactive status to preserve
audit and analytics information.

## 13. Security Considerations

A URL shortener can become an attractive platform for phishing, malware
distribution and spam. Security must be considered at multiple layers.

  Threat                    Mitigation
  ------------------------- ------------------------------------------------------
  Phishing links            Reputation checks and malicious URL detection
  Malware URLs              Integrate threat intelligence services
  API abuse                 Rate limiting and throttling
  Brute-force enumeration   High-entropy identifiers and monitoring
  SQL injection             Parameterised queries
  SSRF                      Avoid server-side fetching of arbitrary destinations
  XSS                       Correctly encode user-controlled data
  Account abuse             Authentication and authorisation
  Data exposure             Encryption at rest and in transit

### Important security design decisions

**1. URL validation**

Allow only permitted schemes, typically HTTP and HTTPS.

Reject:

``` text
javascript:
file:
data:
```

**2. Destination safety**

Do not blindly fetch the original URL from the backend during URL
creation. If external URL reputation checks are required, use a
controlled security integration with network restrictions.

**3. Rate limiting**

Illustrative policies:

``` text
Anonymous user: 20 URL creations/minute
Authenticated user: 100 URL creations/minute
Enterprise user: Configurable quota
```

These are illustrative policies, not universal limits.

**4. Enumeration prevention**

Use sufficiently large identifier spaces and monitor sequential scanning
or suspicious access patterns.

**5. Privacy**

Avoid storing unnecessary personally identifiable information in
analytics events. Apply retention policies and access controls.

## 14. Scalability and Performance Optimisation

Let's examine how we can scale the service as traffic grows.

  Layer                  Scaling strategy
  ---------------------- ----------------------------------------
  API Gateway            Horizontal scaling
  URL Creation Service   Stateless instances
  Redirect Service       Horizontal scaling
  ID Generator           Distributed ID generation
  Redis                  Cluster and replication
  Database               Partitioning and replication
  Kafka                  Topic partitioning and consumer groups
  Analytics              Independent consumer scaling
  CDN                    Edge caching for suitable redirects

### 14.1 CDN integration

A CDN can cache popular redirect responses close to users.

However, there is an important trade-off.

If the original URL changes or is deactivated, a cached 301 response may
continue redirecting users to the old destination.

Therefore:

-   Use carefully controlled cache headers.
-   Prefer short caching periods where destinations are mutable.
-   Invalidate CDN entries when necessary.
-   Consider 302 redirects with controlled TTLs.

Not every URL should be cached at the CDN.

### 14.2 Database read replicas

Read replicas can distribute read traffic, but replication lag must be
considered.

For newly created URLs, an immediate redirect should not depend on a
replica that has not received the latest write.

Use the authoritative database path or an appropriate read-after-write
mechanism for this case.

### 14.3 Multi-region architecture

For a globally distributed service, deploy redirect infrastructure
across multiple geographic regions.

Conceptual architecture:

``` text
                  Global DNS
                      |
               Global Traffic Manager
                 /          \
                /            \
          Region A          Region B
             |                 |
         API Gateway       API Gateway
             |                 |
       Redirect Service  Redirect Service
             |                 |
           Redis             Redis
             |                 |
          Database        Database
                \           /
                 Replication
```

Key design considerations:

-   Active-active redirect services.
-   Regional caching.
-   Replicated URL mappings.
-   Global or region-aware ID generation.
-   Disaster recovery.
-   Consistent URL deactivation.
-   Cross-region replication latency.

For a global platform, URL creation can be regionally distributed,
provided identifier uniqueness is guaranteed globally.

For URL deactivation, stronger propagation guarantees may be needed
because serving a revoked destination can create a security risk.

## 15. Reliability, Availability and Disaster Recovery

For a target availability of 99.99%, the architecture must minimise
single points of failure.

99.99% availability permits approximately:

\[ 43.2`\text{ minutes downtime/year}`{=tex} \]

Reliability measures should include:

-   Multiple application instances across availability zones.
-   Automated health checks.
-   Load balancer failover.
-   Database replication.
-   Redis replication.
-   Kafka replication.
-   Automated backups.
-   Disaster recovery procedures.
-   Circuit breakers.
-   Retry with exponential backoff.
-   Bulkheads and graceful degradation.

### Failure scenario analysis

  -----------------------------------------------------------------------
  Failure                             Expected system behaviour
  ----------------------------------- -----------------------------------
  One application instance fails      Load balancer routes to healthy
                                      instances

  Redis unavailable                   Database fallback with load
                                      protection

  Database primary fails              Automatic database failover

  Kafka unavailable                   Redirect continues; analytics
                                      buffering/degradation

  One availability zone fails         Traffic moves to another zone

  Region unavailable                  Global traffic manager routes to
                                      surviving region

  ID generator unavailable            Existing redirects continue;
                                      creation may be temporarily
                                      unavailable
  -----------------------------------------------------------------------

### Suggested SLOs

  -----------------------------------------------------------------------
  Metric                              Target
  ----------------------------------- -----------------------------------
  Availability                        99.99%

  Redirect latency P95                Below 100 ms

  Redirect latency P99                Below 200 ms

  Successful redirect rate            Above 99.99%, excluding
                                      invalid/expired URLs

  Data durability                     No acknowledged mapping loss

  Analytics processing lag            Below 60 seconds
  -----------------------------------------------------------------------

These are proposed engineering objectives that would need validation
through load testing.

## 16. Monitoring and Observability

Monitoring is essential for operating the platform reliably.

Use three pillars of observability.

### 16.1 Metrics

Monitor:

-   URL creation requests per second.
-   Redirect requests per second.
-   Cache hit ratio.
-   Database read/write latency.
-   Database connection utilisation.
-   Kafka consumer lag.
-   HTTP 4xx and 5xx rates.
-   Redirect latency P95/P99.
-   ID generation failures.
-   Expired URL access attempts.

### 16.2 Logging

Example structured log:

``` json
{
  "timestamp": "2026-11-16T10:30:00Z",
  "service": "redirect-service",
  "shortCode": "aB91xZ2",
  "status": 302,
  "latencyMs": 12,
  "cacheHit": true,
  "traceId": "trace-12345"
}
```

Avoid logging sensitive query parameters, tokens or unnecessary user
information.

### 16.3 Distributed tracing

Use OpenTelemetry-compatible distributed tracing to follow requests
across:

``` text
API Gateway
    |
Redirect Service
    |
Redis
    |
Database
    |
Kafka Producer
```

Tracing helps identify whether latency originates from application
processing, cache misses, database queries or event publishing.

## 17. Important Architectural Trade-offs

This is particularly important in a Principal or Lead Solution Architect
interview.

There is rarely one universally correct design. Every architectural
choice introduces trade-offs.

  ------------------------------------------------------------------------
  Decision          Option A          Option B          Recommendation
  ----------------- ----------------- ----------------- ------------------
  ID generation     Random IDs        Distributed       Distributed IDs
                                      sequence IDs      for predictable
                                                        uniqueness

  Database          SQL               NoSQL             NoSQL for
                                                        large-scale
                                                        key-value access

  Cache             No cache          Redis             Redis for
                                                        read-heavy traffic

  Redirect          301               302               302 for mutable
                                                        destinations

  Analytics         Synchronous       Asynchronous      Asynchronous

  Deployment        Single region     Multi-region      Multi-region for
                                                        global resilience

  Consistency       Eventual          Strong            Strong uniqueness
                                                        and controlled
                                                        read-after-write

  Partitioning      Date-based        Hash-based        Hash-based for
                                                        short-code lookups
  ------------------------------------------------------------------------

### A particularly important trade-off: consistency versus availability

Consider a scenario where a URL is deactivated in Region A but Region B
has not yet received the update.

Region B may continue redirecting users to the original destination.

For ordinary analytics, eventual consistency is acceptable.

For security-sensitive URL deactivation, we need stronger guarantees,
such as:

-   Synchronous revocation propagation.
-   A globally accessible revocation mechanism.
-   Short cache TTLs.
-   Versioned mapping records.
-   Fail-closed behaviour for security-critical cases.

This illustrates why consistency requirements should be defined
separately for different business operations.

## 18. End-to-End Sequence Diagrams

### 18.1 URL creation sequence

``` mermaid
sequenceDiagram
    participant U as User
    participant G as API Gateway
    participant S as URL Service
    participant I as ID Generator
    participant D as Database
    participant R as Redis

    U->>G: POST /api/v1/urls
    G->>S: Validate and forward
    S->>S: Validate original URL
    S->>I: Generate unique ID
    I-->>S: Numeric ID
    S->>S: Encode ID using Base62
    S->>D: Persist URL mapping
    D-->>S: Mapping stored
    S->>R: Populate cache (optional)
    S-->>G: Return shortened URL
    G-->>U: 201 Created
```

### 18.2 URL redirection sequence

``` mermaid
sequenceDiagram
    participant U as User
    participant G as Gateway
    participant S as Redirect Service
    participant R as Redis
    participant D as Database
    participant K as Kafka

    U->>G: GET /aB91xZ2
    G->>S: Forward request
    S->>R: Get URL mapping

    alt Cache hit
        R-->>S: Original URL
    else Cache miss
        R-->>S: Not found
        S->>D: Lookup short code
        D-->>S: URL mapping
        S->>R: Update cache
    end

    S->>S: Check status and expiry
    S-->>U: HTTP 302 Redirect
    S-->>K: Publish click event asynchronously
```

The diagram illustrates the logical flow. In production, the analytics
event should be submitted using a non-blocking, failure-aware mechanism,
and the response must not wait for analytics consumption.

## 19. Technology Stack

A possible implementation using Java and cloud-native technologies:

  Layer                   Technology
  ----------------------- ----------------------------------------
  Programming language    Java 21+
  Application framework   Spring Boot
  API Gateway             Spring Cloud Gateway / managed gateway
  Load balancing          AWS ALB
  Compute                 Kubernetes / AWS ECS
  Database                DynamoDB
  Cache                   Redis / ElastiCache
  Event streaming         Apache Kafka
  Analytics               ClickHouse / data warehouse
  CDN                     CloudFront
  Monitoring              Prometheus + Grafana
  Tracing                 OpenTelemetry
  Logging                 ELK / OpenSearch
  Deployment              Docker + Kubernetes
  Infrastructure          AWS

These are technology choices for one implementation, not mandatory
dependencies.

## 20. Interview Deep-Dive: Questions and Answers

Here are important follow-up questions that a Principal Engineer or
Solution Architect should be able to answer.

**Q1. Why is URL shortening considered a read-heavy system?**

Because each generated URL may be accessed hundreds or thousands of
times. URL creation happens once, whereas redirection happens
repeatedly. This leads to a high read-to-write ratio and makes caching
essential.

**Q2. Why use Base62 encoding?**

Base62 uses digits, lowercase letters and uppercase letters. It provides
a compact representation of numeric IDs, reducing the length of
generated URLs compared with decimal identifiers.

**Q3. Does Base62 guarantee uniqueness?**

Base62 itself does not guarantee uniqueness. Uniqueness comes from the
underlying identifier generation strategy. If two different IDs are
encoded, they produce different codes.

**Q4. Why not use UUIDs?**

UUIDs provide excellent uniqueness characteristics, but their textual
representation is relatively long. Base62 encoding of a suitably
generated numeric ID produces shorter URLs.

**Q5. Why use Redis?**

Redis reduces database reads, improves redirect latency and absorbs
repeated requests for popular URLs.

**Q6. What happens if Redis fails?**

The service falls back to the database with appropriate concurrency
limits and circuit breakers. This preserves correctness but may increase
latency and database load.

**Q7. How would you prevent duplicate short codes?**

Use a globally unique distributed ID generator, Base62 encoding and
database uniqueness constraints. Use atomic conditional writes for
custom aliases.

**Q8. How would you handle millions of redirects per second?**

I would introduce multiple layers of scaling:

1.  CDN for eligible redirect responses.
2.  Regional load balancing.
3.  Horizontally scaled stateless redirect services.
4.  Redis cluster for hot mappings.
5.  Partitioned distributed storage.
6.  Asynchronous analytics.
7.  Traffic shaping and rate limiting.

**Q9. Why use Kafka?**

It decouples redirect processing from analytics. The redirect response
can be returned without waiting for reporting, click aggregation or
fraud analysis.

**Q10. How do you handle cache invalidation?**

Update the database first, then invalidate or update the cache. Use
reliable invalidation events and versioned entries where necessary.

**Q11. How do you support custom aliases?**

Check alias syntax and ownership, then use an atomic conditional insert.
If another request has already claimed the alias, return HTTP 409
Conflict.

**Q12. How would you prevent malicious redirects?**

Validate the destination, restrict URL schemes, integrate threat
intelligence, monitor abuse and provide mechanisms for reporting and
deactivating malicious links.

**Q13. What happens when the same long URL is submitted multiple
times?**

There are two possible business approaches:

-   Generate a new short URL for every request.
-   Reuse an existing short URL for the same user or tenant.

I would default to generating a new URL unless the business requires
deduplication. Reusing mappings introduces ownership, expiry and
custom-alias complications.

**Q14. How would you handle URL expiration?**

Store an expiry timestamp, check it during redirection, invalidate
cached entries and asynchronously clean expired records. Database TTL
deletion should be treated as storage cleanup, not the mechanism
enforcing redirect expiry.

**Q15. How would you design the service for multiple regions?**

Use regional redirect services, regional caching, globally unique IDs
and replicated URL mappings. Define explicit consistency requirements
for creation, modification and revocation.

## 21. Final Architecture Recommendation

For the assumed workload of 10 million URL creations and 1 billion
redirects per day, I would recommend the following architecture:

``` text
             Global DNS / CDN / Load Balancer
                           |
                     API Gateway
                           |
              +------------+------------+
              |                         |
      URL Creation Service       Redirect Service
              |                         |
      Distributed ID Generator      Redis Cluster
              |                         |
           Base62                       |
              |                         |
              +------------+------------+
                           |
                Distributed NoSQL DB
                           |
                    Kafka Event Stream
                           |
             Analytics / Reporting /
                  Fraud Detection
```

### Why this architecture?

The solution balances the following architectural qualities:

1.  **Performance:** Redis and CDN minimise redirect latency.
2.  **Scalability:** Stateless services and distributed storage enable
    horizontal scaling.
3.  **Availability:** Replication and multi-zone deployment reduce
    single points of failure.
4.  **Reliability:** Persistent mappings and controlled failure handling
    protect URL creation.
5.  **Extensibility:** Kafka decouples analytics and other downstream
    capabilities.
6.  **Security:** API-level validation, rate limiting and malicious URL
    detection protect the platform.

## 22. Conclusion

Designing a URL shortener is a useful exercise because it demonstrates
how a seemingly simple application can evolve into a distributed, highly
available platform.

The most important architectural decisions are:

-   Selecting a collision-resistant identifier generation strategy.
-   Using Base62 encoding to produce compact URLs.
-   Choosing a database optimised for key-value lookups.
-   Introducing Redis to support read-heavy traffic.
-   Keeping the redirect path lightweight.
-   Processing analytics asynchronously.
-   Designing for partitioning, replication and multi-region
    availability.
-   Establishing security and observability from the beginning.

The broader lesson is that successful system design is not simply about
choosing technologies. It is about understanding access patterns,
defining quality attributes, evaluating trade-offs and designing for
failure.

> A good distributed system is not one that assumes everything works. It
> is one that continues to provide its most important business
> capabilities even when individual components fail.


#SystemDesign #DistributedSystems #SoftwareArchitecture #Microservices
#SolutionArchitecture
