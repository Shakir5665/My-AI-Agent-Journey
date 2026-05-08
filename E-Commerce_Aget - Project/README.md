# E-Commerce Agent System

A sophisticated multi-agent e-commerce platform built with **Google's Agent Development Kit (ADK)** and **Gemini AI**, demonstrating advanced agent orchestration, state management, and conversational AI workflows.

> **📚 Learning Project** - This project serves as an educational implementation showcasing best practices in building scalable, modular AI agent systems for real-world e-commerce scenarios.

---

## 🎯 Project Overview

The E-Commerce Agent System is a demonstration of how multiple specialized AI agents can work together to handle complex e-commerce workflows. Using natural language processing and intelligent routing, the system guides users through the complete purchase journey—from product discovery to order confirmation.

### Key Highlights

- **Multi-Agent Architecture**: Specialized agents handling distinct domains
- **Intelligent Routing**: Automatic delegation based on user intent
- **Session State Management**: Persistent context across agent interactions
- **Conversational AI**: Natural language understanding via Gemini
- **Modular Design**: Extensible framework for adding new capabilities

---

## 🏗️ System Architecture

### Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER INTERACTION                             │
└───────────────────────────┬─────────────────────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   ROOT: ecommerce_agent       │
            │  (Orchestrator & Greeter)     │
            └───────────────────┬───────────┘
                                │
                    ┌───────────┼───────────┐
                    │ Collects  │ Routes    │
                    │ User Info │ Requests  │
                    └───────────┼───────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
                ▼               ▼               ▼
        ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
        │  CATALOG     │ │  CHECKOUT    │ │   ORDER      │
        │  AGENT       │ │  AGENT       │ │  SUMMARY     │
        │              │ │              │ │  AGENT       │
        │ • Browse     │ │ • Collect    │ │ • Generate   │
        │   Products   │ │   Shipping   │ │   Invoice    │
        │ • Show       │ │   Address    │ │ • Display    │
        │   Details    │ │ • Validate   │ │   Details    │
        │ • Add to     │ │   Cart       │ │ • Confirm    │
        │   Cart       │ │              │ │   Order      │
        └──────┬───────┘ └──────┬───────┘ └──────────────┘
               │                │
               └────────┬───────┘
                        │
                SESSION STATE
        ┌───────────────────────────────┐
        │  • User Details (Name, Email) │
        │  • Product Info (Category)    │
        │  • Cart Items & Quantity      │
        │  • Shipping Address           │
        │  • Order Summary              │
        └───────────────────────────────┘
```

### Agent Communication Flow

```
START
  │
  ├─► Greet User & Collect Details
  │   (Name, Email, Mobile Number)
  │
  ├─► Save to Session State
  │
  ├─► Determine User Intent
  │   ├─ New Purchase? → CATALOG_AGENT
  │   ├─ Ready to Checkout? → CHECKOUT_AGENT
  │   └─ Track Order? → ORDER_SUMMARY_AGENT
  │
  ├─► Process with Appropriate Agent
  │   ├─ CATALOG_AGENT
  │   │  ├─ Show Categories
  │   │  ├─ Display Products
  │   │  └─ Add to Cart
  │   │
  │   ├─ CHECKOUT_AGENT
  │   │  ├─ Collect Address
  │   │  └─ Validate Cart
  │   │
  │   └─ ORDER_SUMMARY_AGENT
  │      ├─ Calculate Total
  │      ├─ Format Invoice
  │      └─ Confirm Order
  │
  └─► END (Order Placed)
```

---

## 📦 Project Structure

```
E-Commerce_Aget - Project/
├── README.md                    # Project documentation
├── requirement.txt              # Python dependencies
│
├── ecommerce_agent/             # Main orchestrator agent
│   ├── __init__.py
│   └── agent.py                # Root agent with workflow orchestration
│
├── catalog_agent/               # Product discovery agent
│   ├── __init__.py
│   └── agent.py                # Handles product browsing & cart management
│
├── checkout_agent/              # Checkout processing agent
│   ├── __init__.py
│   └── agent.py                # Manages shipping & address collection
│
└── order_summary_agent/         # Order confirmation agent
    ├── __init__.py
    └── agent.py                # Generates and displays order summaries
```

---

## ✨ Features

### 1. **Multi-Agent Orchestration**

- Root agent intelligently routes user requests to appropriate sub-agents
- Seamless handoffs between agents with shared session state
- Context preservation across conversations

### 2. **Conversational Interface**

- Natural language understanding powered by Gemini AI
- Friendly, user-focused responses
- Step-by-step guided shopping experience

### 3. **Domain Specialization**

- **Catalog Agent**: Manages product information, categories, comparisons
- **Checkout Agent**: Handles shipping details and cart validation
- **Order Summary Agent**: Generates professional order receipts
- **Root Agent**: Orchestrates workflow and maintains user context

### 4. **Session State Management**

- Persistent storage of user information throughout the session
- Cart management with product details and quantities
- Order tracking with complete lineage

### 5. **Demo Data Integration**

- Pre-configured product categories (Smartphones, Laptops, Headphones)
- Sample pricing and specifications
- Realistic product recommendations

---


## 🎓 Learning Objectives

This project demonstrates:

1. **Agent Architecture Patterns**
   - Hierarchical agent organization
   - Sub-agent delegation and orchestration
   - Agent communication protocols

2. **Natural Language Processing**
   - Intent recognition and routing
   - Context-aware responses
   - Conversational flow management

3. **State Management**
   - Session state persistence
   - Context propagation across agents
   - Data validation and integrity

4. **Software Design Principles**
   - Modular design patterns
   - Separation of concerns
   - Extensibility and maintainability
   - Tool-based architecture

5. **AI/LLM Integration**
   - Working with Gemini API
   - Prompt engineering for specialized roles
   - Tool calling and function execution
   - Structured information extraction

---

## 🛠️ Core Components

### Root Agent (`ecommerce_agent/agent.py`)

**Responsibility**: Orchestration and user onboarding

**Key Functions**:

- `save_user_info()` - Stores user details in session state
- Routes to appropriate sub-agents based on user intent

**Workflow**:

1. Greet user and introduce capabilities
2. Collect personal information (name, email, mobile)
3. Analyze user request and route to relevant agent

### Catalog Agent (`catalog_agent/agent.py`)

**Responsibility**: Product discovery and cart management

**Key Functions**:

- `save_cart()` - Saves selected products to session state
- Display product categories and details
- Handle product comparisons and recommendations

**Product Categories**:

- Smartphones
- Laptops
- Headphones

### Checkout Agent (`checkout_agent/agent.py`)

**Responsibility**: Shipping and payment preparation

**Key Functions**:

- `save_shipping_address()` - Stores delivery address
- Validate cart contents
- Prepare for order summary

### Order Summary Agent (`order_summary_agent/agent.py`)

**Responsibility**: Order finalization and receipt generation

**Key Functions**:

- Read complete order from session state
- Generate professional order summary
- Display total price calculation
- Handle order modifications

---

## 🔌 Dependencies

| Package         | Version | Purpose                                      |
| --------------- | ------- | -------------------------------------------- |
| `google-adk`    | Latest  | Agent Development Kit for building AI agents |
| `python-dotenv` | Latest  | Environment variable management              |


---


## 👨‍💻 Author Notes

**This is a learning project** designed to understand:

- How modern AI agents work together
- Multi-tier agent orchestration patterns
- Conversation flow management
- State persistence in distributed systems
- Building production-grade conversational interfaces

The codebase prioritizes clarity and educational value, making it suitable for:

- AI/ML engineers learning about agents
- Students studying conversational AI
- Developers exploring the Google ADK ecosystem
- Anyone interested in e-commerce system design

---


**Happy Learning! 🚀**

