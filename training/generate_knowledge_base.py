import os
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv  # <── ADD THIS LINE

# Load the environment variables from your .env file
load_dotenv()  # <── ADD THIS LINE (It automatically looks for a .env file)

# Use the exact same seed and data boundaries for structural alignment
np.random.seed(42)

skus = ["Coke500", "Sprite500", "Fanta500", "ThumsUp500"]
regions = ["Bangalore", "Chennai", "Mumbai", "Hyderabad"]

# Configure Gemini using the key now loaded into os.environ
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash')

# ... rest of your script remains exactly the same ...

# Ensure the output directory exists
os.makedirs("knowledge_base", exist_ok=True)

print("Generating synthetic RAG documents...")

for sku in skus:
    for region in regions:
        # Generate random baseline variables for the text, just like your CSV logic
        lead_time = np.random.randint(2, 6)  # 2 to 5 days standard lead time
        moisture_risk = np.random.choice(["High", "Moderate", "Low"], p=[0.3, 0.4, 0.3])
        
        # Build a tailored prompt that forces Gemini to write a specific, structured text document
        prompt = f"""
        You are an enterprise supply chain documentation writer. 
        Generate a highly realistic Standard Operating Procedure (SOP) and Supplier Agreement snippet for the following supply chain target:
        
        - Product SKU: {sku}
        - Distribution Hub: {region} Region
        - Standard Logistics Lead Time: {lead_time} business days
        - Regional Environmental Vulnerability: {moisture_risk} risk of seasonal disruption
        
        Include the following sections in clean text format:
        1. LOGISTICS & DISTRIBUTION CONTRACT: Define the primary supplier guidelines and specify that if temperature peaks or extreme weather happens in {region}, logistics buffers must increase.
        2. REGIONAL RISK FACTOR: Explain how the regional climate profile or local disruptions (like monsoons or peak summer demands) specifically alter fulfillment capacity for {sku}.
        3. CONTINGENCY STRATEGY: Define a rule for emergency procurement actions if safety stock drops critically.
        
        Keep it professional, detailed, and do not use markdown code block wrappers (like ```).
        """
        
        try:
            # Generate the text context via Gemini
            response = model.generate_content(prompt)
            document_content = response.text
            
            # Save it to a dedicated text file named clearly by SKU and Region
            filename = f"knowledge_base/SOP_{sku}_{region}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(document_content)
                
            print(f"-> Created: {filename}")
            
        except Exception as e:
            print(f"Error generating data for {sku} in {region}: {e}")

print("\nAll knowledge base files generated successfully inside 'knowledge_base/' directory!")