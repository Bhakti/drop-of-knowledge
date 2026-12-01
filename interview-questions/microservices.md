

API gateway - Apigee, Nginix,


Apigee is the front desk receptionist and billing department at the building entrance. It verifies identities, handles payments, and manages visitor passes.


Google Cloud Apigee (The Business Edge)

Apigee is a full-lifecycle API management platform. You use it when you treat your APIs as products intended for external consumption (by mobile apps, partners, or third-party developers).


NGINX (The High-Performance Gateway & Proxy)

NGINX is a lightweight, ultra-fast reverse proxy, web server, and load balancer. In a microservice ecosystem, it is frequently used as a Kubernetes Ingress Controller or an edge router.

Traffic Routing: It takes massive amounts of raw internet traffic and splits it across your infrastructure

Performance: It excels at caching static content and handling TLS/SSL termination with minimal resource footprint.

Custom Customization: Many teams use the open-source version to build out highly tailored API gateways manually.


 Service Mesh (The Internal Glue)

A Service Mesh (such as Istio or Linkerd) manages how internal services talk to each other after traffic has passed the front door. It intercepts traffic using sidecar proxies (like Envoy) without requiring code changes.

• Zero-Trust Security: It automatically forces mutual TLS (mTLS) between microservices so internal traffic is always encrypted.
• Resilience: It automatically handles network retries, timeouts, and circuit-breaking when internal services lag.
• Traffic Splitting: It makes canary deployments (e.g., sending 10% of internal traffic to v2 of a database) seamless.

OpenTelemetry is an open-source instrumentation standard, while Dynatrace and Datadog are commercial, full-stack observability platforms.


# When would you choose a modular monolith instead of microservices?


