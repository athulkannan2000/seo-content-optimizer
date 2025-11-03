# Quick Start Guide

Get up and running with the Adaptive Content Optimizer in 5 minutes!

## Prerequisites

- **Python 3.10+** installed
- **16GB RAM** minimum (24GB recommended)
- **10GB free disk space**

## Installation

### 1. Install Ollama

**Windows (PowerShell):**
```powershell
winget install Ollama.Ollama
```

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Start Ollama Service

**Windows:**
Ollama starts automatically after installation. Check system tray.

**macOS/Linux:**
```bash
ollama serve
```

### 3. Pull the Model

```bash
ollama pull qwen2.5-coder:14b
```

This will download ~8GB. For faster testing, use the 7B model:
```bash
ollama pull qwen2.5-coder:7b
```

### 4. Clone & Setup Project

```bash
# Clone repository
git clone <repository-url>
cd ADv-Agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## First Run

### Basic Example

```bash
python adaptive_optimizer.py --product "Wireless Headphones" --iterations 5
```

### With Custom Audience

```bash
python adaptive_optimizer.py \
  --product "Eco-Friendly Water Bottle" \
  --target-audience "environmentally conscious millennials" \
  --iterations 5 \
  --verbose
```

### Expected Output

```
🚀 Starting Adaptive Content Optimization

🎯 User Goal: Create compelling product description that maximizes user engagement

✓ Task Decomposition Complete
  1. feature_analysis
  2. audience_insights
  3. content_generation (iterative)

🔄 Starting Adaptive Optimization Loop

🎯 Iteration 1/5
📊 Composite Score: 0.72
   Readability: 0.75 | Engagement: 0.68 | Sentiment: 0.80 | Clarity: 0.70
🔄 Adapting strategy...

🎯 Iteration 2/5
📊 Composite Score: 0.81
   Readability: 0.78 | Engagement: 0.82 | Sentiment: 0.85 | Clarity: 0.78
✨ New best score: 0.810
🔄 Adapting strategy...

...

✅ Convergence achieved at iteration 4!
Final Score: 0.872

📊 Optimization Results
┌─────────────────┬────────────────────────────────────┐
│ Metric          │ Value                              │
├─────────────────┼────────────────────────────────────┤
│ Product         │ Wireless Headphones                │
│ Target Audience │ general consumers                  │
│ Iterations      │ 4                                  │
│ Final Score     │ 0.872                              │
│ Improvement     │ +0.152                             │
└─────────────────┴────────────────────────────────────┘

📝 Final Optimized Content:
[Generated content appears here]

✅ Optimization complete!
```

## Interactive Jupyter Demo

```bash
jupyter notebook demo_adaptive_optimization.ipynb
```

Run all cells to see:
- Optimization progress visualization
- Metric evolution charts
- Strategy adaptation analysis
- Multi-product comparisons

## Troubleshooting

### "Model not found"
```bash
# Verify Ollama is running
ollama list

# Pull the model
ollama pull qwen2.5-coder:14b
```

### "Connection refused"
```bash
# Check Ollama service
# Windows: Check system tray
# macOS/Linux:
ollama serve
```

### "Out of memory"
Use a smaller model:
```bash
ollama pull qwen2.5-coder:7b
python adaptive_optimizer.py --model qwen2.5-coder:7b --product "Test Product"
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Next Steps

1. **Customize Metrics**: Edit `feedback_simulator.py` to add domain-specific evaluation criteria
2. **Try Different Models**: Test with `deepseek-r1:8b` or `llama3.2:latest`
3. **Extend Use Cases**: Adapt for code generation, data analysis, or report writing
4. **Integrate Real Feedback**: Replace `FeedbackSimulator` with actual user engagement APIs

## Performance Tips

- **First run is slower**: Model loading takes 10-30 seconds
- **Reduce iterations**: Use `--iterations 3` for faster testing
- **Lower temperature**: Add `--threshold 0.80` for quicker convergence
- **Use GPU**: Ollama automatically uses GPU if available (NVIDIA/AMD)

## Getting Help

- Check `README.md` for detailed documentation
- Review `config.py` for configuration options
- Run tests: `pytest tests/ -v`
- Open an issue on GitHub

---

**Ready to explore autonomous LLM systems? Start experimenting!** 🚀
