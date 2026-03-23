import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load configuration from the .env file (in the current directory or the root directory)
load_dotenv()

class TaxiFraudAgent:
    def __init__(self):
        # Retrieve the Google AI API key from the .env file
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("Please configure GOOGLE_API_KEY in the .env file")
        
        # Configure the new Gemini SDK (google-genai library)
        self.client = genai.Client(api_key=api_key)
        
        # Set paths to the knowledge files in the current directory
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.knowledge_dir = os.path.join(self.base_dir, "knowledge")
    
    def _read_file(self, filepath):
        if not os.path.exists(filepath):
            return f"[Warning: Could not find file {os.path.basename(filepath)}]"
            
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()

    def analyze_transaction(self, transaction_data: dict) -> str:
        """
        Input: A dictionary containing the features of the transaction to be checked.
        Output: A string containing the analysis report (explaining why it is considered fraud).
        """
        # 1. Read the knowledge base (Scenarios & Feature Definitions)
        scenarios_text = self._read_file(os.path.join(self.knowledge_dir, "scenarios.md"))
        features_text = self._read_file(os.path.join(self.knowledge_dir, "features.md"))
        
        # 2. Construct the System Prompt (Skill Workflow)
        system_prompt = f"""You are a Fraud Analysis Expert specializing in Taxi Ride-Hailing.
Your purpose is to help the Operations Team easily UNDERSTAND and EXPLAIN why a specific trip was flagged as risky (Fraud) by the model, enabling them to make quick decisions (block, penalize, or ignore).

Here is your DOMAIN KNOWLEDGE:

--- DEFINED FRAUD SCENARIOS (PAY ATTENTION TO THESE PATTERNS) ---
{scenarios_text}

--- FEATURE DEFINITIONS (DATA DICTIONARY) ---
{features_text}

YOUR TASK (Please follow these steps):
1. [UNDERSTAND CONTEXT]: Read the feature values of the transaction and cross-reference them with the "FEATURE DEFINITIONS" to visualize the real-world situation (e.g., "Booking distance is 5m and IP matches" => The driver and customer are sitting next to each other).
2. [IDENTIFY MOTIVE]: Based on this real-world visualization, compare it with the descriptions in the "FRAUD SCENARIOS" to determine which fraudulent motive perfectly matches this behavior.
3. [CONCLUDE]: Output a clear, easy-to-understand report for the business operations staff.

REQUIRED OUTPUT FORMAT:
📌 **Most Likely Scenario:** <Scenario Name>
🚨 **Red Flags:** 
- [<Feature 1 Name>]: <Value> ➜ <Explanation of why this is a violation based on knowledge>
- [<Feature 2 Name>]: <Value> ➜ <Explanation of why this is a violation based on knowledge>
"""

        # 3. User Prompt embedding the Data
        user_prompt = f"""Please analyze the risk signals from the following suspected transaction:
```json
{json.dumps(transaction_data, indent=4, ensure_ascii=False)}
```
"""

        # 4. Send the request to Gemini
        print(f"Analyzing transaction {transaction_data.get('transaction_id')}...")
        try:
            # Call the new `google-genai` SDK.
            response = self.client.models.generate_content(
                model='gemini-3.1-flash-lite-preview',
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.2, # Keep temperature low strictly for logic and reasoning, minimizing hallucinations
                )
            )
            return response.text
        except Exception as e:
            return f"An error occurred while calling the Gemini Agent: {str(e)}"

if __name__ == "__main__":
    # Test the Agent
    agent = TaxiFraudAgent()
    
    # Load the mock transaction data
    sample_path = os.path.join(agent.base_dir, "sample_transaction.json")
    if os.path.exists(sample_path):
        with open(sample_path, 'r', encoding='utf-8') as f:
            sample_txns = json.load(f)
            
        if isinstance(sample_txns, dict):
            sample_txns = [sample_txns]
            
        for i, txn in enumerate(sample_txns):
            result = agent.analyze_transaction(txn)
            print("\n" + "="*50)
            print(f"🎯 FRAUD ANALYSIS REPORT FOR: {txn.get('transaction_id', f'TXN-{i+1}')}")
            print("="*50)
            print(result)
    else:
        print("Mock transaction file not found.")
