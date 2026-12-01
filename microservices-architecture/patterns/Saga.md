# SAGA
## Distributed Transaction
A Distributed Transaction is a transaction that involves multiple systems or databases working together to complete a single task. All participating systems must successfully complete their part for the transaction to be considered successful.

## Need of SAGA Design Pattern
The SAGA Design Pattern is needed to manage distributed transactions in microservices without using complex protocols like 2PC. It improves scalability, availability, and fault tolerance by allowing services to execute transactions independently.

Services perform local transactions independently, eliminating blocking and single points of failure.
Uses compensating transactions to undo completed steps and maintain data consistency when failures occur.

## Defination
The SAGA Design Pattern is used to manage distributed transactions across multiple microservices. It divides a large transaction into a series of smaller local transactions that are executed independently by different services.

Each service performs its own transaction and coordinates with other services through events or commands.
If a transaction step fails, compensating actions are executed to undo previously completed operations.


#### Example
An e-commerce order process is the most common example of the Saga design pattern in microservices. It breaks a single large transaction into smaller local transactions managed across independent services


E-Commerce Saga Flow (Orchestration Example)

In an orchestration-based saga, a central Saga Orchestrator manages the steps and triggers compensating transactions (rollbacks) if any step fails.

1. Step 1: Create Order
	• Action: The Order Service creates a pending order.
	• Saga Command: Instructs the Inventory Service to reserve stock.
2. Step 2: Reserve Inventory
	• Action: The Inventory Service locks the items in stock.
	• Saga Command: If successful, the orchestrator instructs the Payment Service to charge the customer.
3. Step 3: Process Payment (Failure Scenario)
	• Action: The Payment Service attempts to charge the card, but fails (e.g., insufficient funds).
	• Compensating Action:
		• The orchestrator tells the Inventory Service to release the reserved stock.
		• The orchestrator tells the Order Service to mark the order as Cancelled.



## Two Main Approaches to Implementation

Orchestration-Based Approach (Centralized)

• Orchestration: A central coordinator (the orchestrator) tells each service what to do and listens for success or failure.

A single SAGA Execution Coordinator (orchestrator) controls the flow of the entire saga.
The orchestrator tells each service when to start, what to do, and when to proceed to the next step.
The orchestrator has detailed knowledge of each service and their responsibilities in the saga.
The orchestrator manages failure recovery and calls the compensating actions if needed.

Choreography-Based Approach (Event-Driven)

• Choreography: Services act independently by listening to and publishing events to a message broker (like Kafka or RabbitMQ) without a central controller

There is no central coordinator; each service knows what to do next and triggers the next step by emitting events.
Services communicate through events (e.g., via message queues or event streams). Each service listens for events and performs its own action when the event occurs.
Services operate independently and don’t need to know about each other’s details, just the events they need to react to.
If a service fails, it publishes a failure event, and other services can listen to it and perform compensating actions.


# References
* https://www.geeksforgeeks.org/system-design/saga-design-pattern/


