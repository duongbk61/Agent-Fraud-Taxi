# Agent Fraud Taxi 🚕🕵️‍♂️

An AI-powered reasoning agent designed to explain why a taxi or ride-hailing transaction is flagged as fraudulent. 

Instead of an opaque `Yes/No` output from a traditional Machine Learning model or Rule Engine, this agent leverages **Google Gemini** (via the modern `google-genai` SDK) to act as a logic engine. It dynamically cross-references raw numerical transaction features against business-defined "Fraud Scenarios" and "Feature Meanings." The result is a highly readable, human-like investigation report that helps the Operations & Risk teams make confident decisions.

## 🤔 Why This Matters? (The Agility of Agents)

In a traditional fraud detection system, updating a Machine Learning model or a complex Rules Engine to catch a *newly discovered* fraud pattern often takes **weeks** of data collection, retraining, backtesting, and deployment.

With this Agentic approach, adapting to new threats takes **seconds**. If fraudsters invent a new trick tomorrow, your Operations or Risk team simply opens the `knowledge/scenarios.md` text file, describes the new scheme in **plain English**, and the Agent immediately understands and begins catching it. 

This unparalleled **agility** bridges the gap between rigid data metrics and rapid business response—empowering non-technical staff to steer the AI's logic directly.

## ✨ Features
- **Scenario Knowledge Base**: An easily maintainable markdown file (`knowledge/scenarios.md`) outlining common fraud motives (e.g., Ghost Rides, Account Takeover, GPS Spoofing, Unpaid Collusions).
- **Feature Dictionary**: A straightforward definition file (`knowledge/features.md`) bridging hard data metrics to physical, real-world actions.
- **Explainable AI (XAI)**: Transforms raw ML triggers into human-readable rationale.
- **Batch Processing**: Capable of simultaneously evaluating a structured JSON array containing multiple suspended transactions.

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/Agent-Fraud-Taxi.git
   cd Agent-Fraud-Taxi
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up authentication:**
   Create a `.env` file in the root directory and securely add your Google Gemini API key (this file is ignored by Git):
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

## 🛠️ Usage

Simply run the agent script directly to analyze the batch of sample transactions defined in `sample_transaction.json`:
```bash
python taxi_fraud_agent.py
```

### Example Input
```json
{
    "transaction_id": "TXN-0000001",
    "trip_distance_km": 0.5,
    "duration_mins": 1.2,
    "ip_address_match": true,
    ...
}
```

### Example AI Output
```text
🎯 FRAUD ANALYSIS REPORT FOR: TXN-0000001
==================================================
📌 **Most Likely Scenario:** Scenario 1: Ghost Ride / Brush Farming (Promotion Abuse)

🚨 **Red Flags:**
- [duration_mins]: 1.2 ➜ Completed trips taking less than 2 minutes have a very high risk of being fake.
- [ip_address_match]: True ➜ The driver and customer share the same IP address, meaning there is a 99% chance they are colluding and sitting next to each other.
- [promo_value_ratio]: 0.95 ➜ A 95% discount strongly incentivizes fraudsters to abuse promotions.
```
