import sys
try:
    import agno
    print("agno imported successfully")
except ImportError as e:
    print(f"Failed to import agno: {e}")
    sys.exit(1)

try:
    from agno.agent import Agent
    print("agno.agent.Agent imported successfully")
except Exception as e:
    print(f"Error importing Agent: {e}")

try:
    from agno.models.openrouter import OpenRouter
    print("agno.models.openrouter.OpenRouter imported successfully")
except Exception as e:
    print(f"Error importing OpenRouter: {e}")

try:
    from agno.models.openai import OpenAIChat
    print("agno.models.openai.OpenAIChat imported successfully")
except Exception as e:
    print(f"Error importing OpenAIChat: {e}")
