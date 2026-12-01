What is an Event-Driven Architecture?

An event-driven architecture uses events to trigger and communicate between decoupled services and is common in modern applications built with microservices

Event-driven architectures have three key components: event producers, event routers/brokers or message brokers or or ingestion services, and event consumers.

A producer publishes an event to the router, which filters and pushes the events to consumers. Producer services and consumer services are decoupled, which allows them to be scaled, updated, and deployed independently.

There are two main types of routers used in event-driven architectures: event buses and event topics. 

Publish-subscribe: The publish-subscribe messaging infrastructure tracks subscriptions. When an event is published, it sends the event to each subscriber

Event streaming: Events are written to a log. Events are strictly ordered within a partition and are durable. Clients don't subscribe to the stream. Instead, a client can read from any part of the stream. The client is responsible for advancing their position in the stream, which means that a client can join at any time and can replay events. This replayability supports recovery scenarios, late-arriving consumers, and reprocessing after a bug fix.

At AWS, we offer Amazon EventBridge to build event buses and Amazon Simple Notification Service (SNS) to build event topics.


On the consumer side, there are some common variations:

Simple event processing: An event immediately triggers an action in the consumer. 
Basic event correlation: A consumer processes a few discrete business events, correlates them by an identifier, and persists information from earlier events to use when it processes later events. 
Complex event processing: A consumer uses a technology like Azure Stream Analytics to analyze a series of events and identify patterns in the event data. For example, you can aggregate readings from an embedded device over a time window and generate a notification if the moving average exceeds a specific threshold
Event stream processing: Use a data streaming platform, such as Apache Kafka, as a pipeline to ingest events and feed them to stream processors. The stream processors act to process or transform the stream


When to use this architecture
You should use this architecture when the following conditions are true:

    Multiple subsystems must process the same events.

    Real-time processing with minimum time lag is required.

    Complex event processing, such as pattern matching or aggregation over time windows, is required.

    High volume and high velocity of data are required, such as with IoT.

    You need to decouple producers and consumers for independent scalability and reliability goals.`






