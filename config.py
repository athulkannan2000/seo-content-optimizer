"""
Configuration settings for the Adaptive Content Optimizer
"""

# Model Configuration
MODELS = {
    'fast': 'qwen2.5-coder:7b',
    'balanced': 'qwen2.5-coder:14b',
    'powerful': 'deepseek-r1:latest',
    'lightweight': 'llama3.2:latest'
}

DEFAULT_MODEL = 'qwen2.5-coder:14b'

# Ollama Configuration
OLLAMA_BASE_URL = 'http://localhost:11434'
OLLAMA_TIMEOUT = 120  # seconds

# Optimization Parameters
MAX_ITERATIONS = 10
CONVERGENCE_THRESHOLD = 0.85
MIN_IMPROVEMENT = 0.02  # Minimum score improvement to continue

# Evaluation Weights
METRIC_WEIGHTS = {
    'readability': 0.25,
    'engagement': 0.35,
    'sentiment': 0.20,
    'clarity': 0.20
}

# Temperature Adaptation
TEMPERATURE_RANGE = (0.3, 0.9)
TEMPERATURE_ADJUSTMENT_RATE = 0.1

# Feedback Simulation Parameters
ENGAGEMENT_KEYWORDS = [
    'transform', 'discover', 'unlock', 'revolutionary', 'exclusive',
    'limited', 'proven', 'guaranteed', 'free', 'new', 'save', 'you'
]

POWER_WORDS = [
    'amazing', 'incredible', 'stunning', 'breakthrough', 'innovative',
    'premium', 'ultimate', 'essential', 'perfect', 'best'
]

# Logging
VERBOSE = False
LOG_FILE = 'optimization_log.json'
