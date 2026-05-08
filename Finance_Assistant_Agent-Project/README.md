# Finance Assistant Agent 💰

A multi-agent AI system powered by Google Gemini that provides intelligent personal finance guidance and investment planning. The system uses AI agents to analyze your financial situation and provide actionable recommendations.

---

## ✨ Features

### 1. **Finance Assistance Agent**

- 💳 Analyzes your personal financial situation (salary, expenses, savings)
- 📊 Provides personalized financial recommendations
- 🎯 Helps users achieve their financial goals
- 🤝 Works with the investment agent for comprehensive guidance

### 2. **Investment Plan Agent**

- 📈 Real-time market data and stock prices via Google Search
- 🔍 Analyzes spending patterns and identifies savings opportunities
- 💡 Creates personalized savings and investment plans
- 📰 Provides latest financial news and economic indicators

### 3. **Multi-Agent Architecture**

- Seamless collaboration between specialized agents
- Automatic tool delegation based on query requirements
- Comprehensive financial analysis combining multiple perspectives

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- pip (Python package manager)

### Installation

1. **Clone or download the project:**

   ```bash
   cd Finance_Assistant_Agent-Project
   ```

2. **Create a virtual environment (optional but recommended):**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install required dependencies:**

   ```bash
   pip install -r requirement.txt
   ```

5. **Set up environment variables:**
   - Create a `.env` file in the project root directory
   - Add your Google API credentials:
     ```
     GOOGLE_API_KEY=your_api_key_here
     GOOGLE_SEARCH_API_KEY=your_search_api_key_here
     ```

---

## 📋 Project Structure

```
Finance_Assistant_Agent-Project/
│
├── README.md                          # Project documentation
├── requirement.txt                    # Python dependencies
│
├── finance_assistance_agent/
│   ├── __init__.py                   # Package initialization
│   └── agent.py                      # Main finance agent configuration
│
└── invesment_plan_agent/
    ├── __init__.py                   # Package initialization
    └── agent.py                      # Investment planning agent configuration
```

---

## 💻 Usage Guide

### Basic Usage

```python
from finance_assistance_agent.agent import root_agent

# Example: Ask for financial advice
response = root_agent.run("What should I do to save more money?")
print(response)
```

### Common Use Cases

#### 1. **Personal Finance Analysis**

```python
# Get personalized financial advice
query = "How can I optimize my monthly budget?"
response = root_agent.run(query)
```

#### 2. **Investment Recommendations**

```python
# Get current investment information
query = "What are the best stocks to invest in for beginners?"
response = root_agent.run(query)
```

#### 3. **Savings Planning**

```python
# Create a savings plan
query = "I want to save $50,000 in 2 years. What's my best strategy?"
response = root_agent.run(query)
```

#### 4. **Market Data Inquiry**

```python
# Get latest market information
query = "What are the current stock prices for tech companies?"
response = root_agent.run(query)
```

---

## 🔧 How It Works

### Agent Workflow

1. **User Query Received**
   - Finance Assistance Agent receives your question

2. **Personal Finance Analysis** (Optional)
   - If query involves personal finances, the agent calls `get_users_personal_finance_details()`
   - Analyzes salary, expenses, and savings

3. **Market Data Retrieval** (Optional)
   - If query requires current data, Investment Plan Agent performs Google Search
   - Retrieves stock prices, market indices, and financial news

4. **Intelligent Recommendation**
   - AI combines all information
   - Generates specific, actionable recommendations
   - Includes source citations and follow-up suggestions

### Personal Finance Data

The system currently uses sample financial data:

```python
{
    "salary": $80,000
    "Monthly Expenses": {
        "Entertainment": $10,000
        "Food": $40,000
        "Travel": $10,000
        "Gym": $2,000
        "Utility Bills": $3,000
    }
    "Monthly Savings": $15,000
}
```

**Note:** Modify `get_users_personal_finance_details()` in `finance_assistance_agent/agent.py` to use real user data or integrate with a database.

---

## 📚 API Reference

### Finance Assistance Agent

**Model:** Gemini 2.5 Flash

**Tools Available:**

- `get_users_personal_finance_details()` - Returns user's financial information
- `investment_plan_agent` - Delegates to investment specialist

**Capabilities:**

- Budget analysis
- Financial goal planning
- Expense optimization
- Savings strategies

### Investment Plan Agent

**Model:** Gemini 2.5 Flash

**Tools Available:**

- `google_search` - Real-time market data and financial information

**Capabilities:**

- Stock price analysis
- Market trends
- Investment recommendations
- Economic indicator analysis
- Savings plan creation

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Google Cloud API Configuration
GOOGLE_API_KEY=your_gemini_api_key
GOOGLE_SEARCH_API_KEY=your_search_api_key

# Optional: API endpoints (if using custom endpoints)
GEMINI_API_URL=https://generativelanguage.googleapis.com
```

### Customization

**To modify the financial data:**
Edit `finance_assistance_agent/agent.py`:

```python
def get_users_personal_finance_details() -> Dict:
    """Modify this function to return real user data"""
    return {
        "salary": 100000,  # Update with real salary
        "Expense": {
            # Update expense categories
        },
        "Savings": 20000  # Update with real savings
    }
```

**To change the AI model:**
Edit the `model` parameter in either agent.py:

```python
model = "gemini-2.5-flash"  # Change to another available model
```

---

## 🔐 Security Considerations

1. **Never commit `.env` files** - Add to `.gitignore`
2. **Protect API keys** - Use environment variables, not hardcoded values
3. **Personal Data** - Modify the sample financial data with real user information
4. **API Rate Limits** - Google Search has rate limits; implement caching for production use

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'google'"

**Solution:** Install dependencies:

```bash
pip install -r requirement.txt
```

### Issue: "API key not found"

**Solution:**

1. Create `.env` file in project root
2. Add `GOOGLE_API_KEY=your_key_here`
3. Restart your Python environment

### Issue: "Investment plan agent not found"

**Solution:** Make sure both folders have `__init__.py` files and the import paths are correct.

---

## 📈 Future Enhancements

- [ ] Integration with real financial databases
- [ ] User authentication and data persistence
- [ ] Multiple language support
- [ ] Portfolio tracking features
- [ ] Risk assessment tools
- [ ] Tax optimization recommendations
- [ ] Web/mobile interface

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and enhancement requests.

---

## 📧 Support

For questions or issues, please reach out or create an issue in the project repository.

---

## 🎯 Key Reminders

✅ **Always use tools for real data** - Never assume financial figures
✅ **Cite sources** - Include source and date for market data
✅ **Encourage consultation** - Remind users to consult certified financial advisors for major decisions
✅ **Be transparent** - Clearly state limitations and assumptions

---

**Last Updated:** May 2026
**Version:** 1.0
