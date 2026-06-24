import os

# --- Mock Claude Model Definitions (simulating different tiers) ---
# In a real scenario, these would reflect actual Anthropic pricing and capabilities.
CLAUDE_MODELS = {
    "haiku": {
        "name": "claude-3-haiku-20240307",
        "cost_per_1k_tokens_input": 0.00025, # Example cost
        "cost_per_1k_tokens_output": 0.00125, # Example cost
        "capability": "fast, cost-effective, good for simple tasks",
        "priority": 1 # Lower priority means simpler tasks
    },
    "sonnet": {
        "name": "claude-3-sonnet-20240229",
        "cost_per_1k_tokens_input": 0.003, # Example cost
        "cost_per_1k_tokens_output": 0.015, # Example cost
        "capability": "balanced, general-purpose, moderate complexity",
        "priority": 2
    },
    "opus": {
        "name": "claude-3-opus-20240229",
        "cost_per_1k_tokens_input": 0.015, # Example cost
        "cost_per_1k_tokens_output": 0.075, # Example cost
        "capability": "highly intelligent, complex reasoning, high-value tasks",
        "priority": 3 # Higher priority means more complex/critical tasks
    }
}

# --- Layer 1: Request Classification ---
def classify_request(prompt: str) -> str:
    """
    Classifies the request based on its complexity and urgency.
    This is the first layer of the smart routing system.
    """
    prompt_length = len(prompt.split()) # Word count as a simple proxy for complexity

    if "urgent" in prompt.lower() or "critical" in prompt.lower():
        return "urgent" # Urgent requests might bypass complexity and go to a higher tier
    elif "analyze" in prompt.lower() or "strategic" in prompt.lower() or prompt_length > 150:
        return "complex"
    elif "summarize" in prompt.lower() or "explain" in prompt.lower() or prompt_length > 50:
        return "moderate"
    else:
        return "simple"

# --- Layer 2: Model Selection Logic ---
def select_model(request_classification: str) -> dict:
    """
    Selects the most appropriate Claude model based on the request classification.
    This is the second layer, applying business logic for cost-efficiency vs. capability.
    """
    if request_classification == "urgent":
        # For urgent requests, prioritize Opus for reliability, despite cost
        return CLAUDE_MODELS["opus"]
    elif request_classification == "complex":
        # For complex tasks, Sonnet is a good balance of cost and capability
        return CLAUDE_MODELS["sonnet"]
    elif request_classification == "moderate":
        # Moderate tasks are well-suited for Sonnet
        return CLAUDE_MODELS["sonnet"]
    else: # simple
        # Simple tasks should always go to Haiku for maximum cost savings
        return CLAUDE_MODELS["haiku"]

# --- Layer 3: API Call Simulation (or actual API call in a real system) ---
def simulate_api_call(model_info: dict, prompt: str):
    """
    Simulates making an API call to the selected model.
    In a real system, this would involve using the Anthropic SDK.
    This is the third layer, executing the request with the chosen model.
    """
    # For demonstration, we'll just print the chosen model and estimated cost.
    # A real implementation would use: from anthropic import Anthropic; client = Anthropic(...)

    input_tokens = len(prompt.split()) # Rough token count for cost estimation
    output_tokens = input_tokens * 1.5 # Assume output is 1.5x input length for simplicity

    estimated_cost = (input_tokens / 1000 * model_info["cost_per_1k_tokens_input"]) + \
                     (output_tokens / 1000 * model_info["cost_per_1k_tokens_output"])

    print(f"\n--- Routing Decision ---")
    print(f"Prompt: '{prompt[:70]}...'" if len(prompt) > 70 else f"Prompt: '{prompt}'")
    print(f"Selected Model: {model_info['name']} ({model_info['capability']})")
    print(f"Estimated Cost for this request: ${estimated_cost:.5f}")
    print(f"--- End Routing Decision ---\n")

def main():
    # Ensure API key is set (even if not used for actual calls in this demo)
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Warning: ANTHROPIC_API_KEY environment variable not set. "
              "This example simulates routing but won't make actual API calls.")
        print("Set it if you were to integrate with the real Claude API.")

    # Example prompts to demonstrate the routing
    prompts = [
        "Hello, how are you?", # Simple
        "Summarize the key points of the recent climate report.", # Moderate
        "Analyze the market trends for Q3 and provide strategic recommendations for product development, this is urgent.", # Complex & Urgent
        "Explain the concept of quantum entanglement in simple terms.", # Moderate
        "Generate a short creative story about a talking cat.", # Simple
        "Perform a deep dive analysis on the socio-economic impact of AI on global labor markets, providing a detailed report.", # Complex
    ]

    print("--- Demonstrating 3-Layer Smart Routing for Claude API ---")

    for i, prompt in enumerate(prompts):
        print(f"\nProcessing Request {i+1}:")
        # Layer 1: Classify the incoming request based on its content
        request_type = classify_request(prompt)
        print(f"  [Layer 1] Request classified as: '{request_type}'")

        # Layer 2: Select the optimal model based on the classification
        chosen_model = select_model(request_type)
        print(f"  [Layer 2] Optimal model selected: '{chosen_model['name']}'")

        # Layer 3: Simulate the API call with the chosen model
        simulate_api_call(chosen_model, prompt)

if __name__ == "__main__":
    main()
