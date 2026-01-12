# LLM Cost Calculator

[![PyPI version](https://badge.fury.io/py/llm-cost-calculator.svg)](https://pypi.org/project/llm-cost-calculator/)
[![Downloads](https://pepy.tech/badge/llm-cost-calculator)](https://pepy.tech/project/llm-cost-calculator)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Calculate and estimate costs for LLM API calls across all major providers!**

Stop guessing your AI costs. Get instant, accurate pricing for GPT-4, Claude, Gemini, and more.

## Features

- Calculate costs for 20+ LLM models
- Support for all major providers (OpenAI, Anthropic, Google, Mistral, Meta)
- Beautiful terminal output with rich formatting
- Compare costs across all models instantly
- Monthly cost estimation based on usage patterns
- Find the cheapest model for your use case
- Python API for programmatic access
- Up-to-date pricing (January 2026)

## Installation

```bash
pip install llm-cost-calculator
```

## Quick Start

### Calculate cost for specific usage
```bash
llm-cost gpt-4 1000 500
# GPT-4: 1,000 input + 500 output tokens
```

### Compare all models
```bash
llm-cost --compare 10000 5000
# Shows ranked list of all models by cost
```

### Find the cheapest option
```bash
llm-cost --cheapest 10000 5000
# Automatically finds the most cost-effective model
```

### Estimate monthly costs
```bash
llm-cost --monthly 100 gpt-4 1000 500
# 100 requests/day with 1,000 input + 500 output tokens
```

### List all models
```bash
llm-cost --list
# Shows all available models with pricing
```

### Filter by provider
```bash
llm-cost --list --provider OpenAI
# Show only OpenAI models
```

## Supported Providers & Models

### OpenAI
- GPT-4 Turbo, GPT-4, GPT-4 32K
- GPT-3.5 Turbo, GPT-3.5 Turbo 16K
- GPT-4o, GPT-4o Mini

### Anthropic
- Claude 3 Opus, Sonnet, Haiku
- Claude 3.5 Sonnet

### Google
- Gemini Pro, Gemini Pro Vision
- Gemini 1.5 Pro, Gemini 1.5 Flash

### Mistral AI
- Mistral Small, Medium, Large

### Meta
- Llama 3 70B, Llama 3 8B

## Example Output

```
╭─────────────── Cost Estimate ───────────────╮
│ OpenAI - GPT-4 Turbo                       │
│                                            │
│ 💰 Total Cost: $0.2000                    │
│ 📊 Total Tokens: 15,000                   │
│                                            │
│ Input: 10,000 tokens = $0.1000            │
│ Output: 5,000 tokens = $0.1500            │
╰────────────────────────────────────────────╯
```

## CLI Usage

```
usage: llm-cost [-h] [--compare] [--monthly REQUESTS_PER_DAY]
                [--days DAYS] [--list] [--provider PROVIDER]
                [--cheapest] [-v]
                [model] [input_tokens] [output_tokens]

positional arguments:
  model                 Model identifier (e.g., gpt-4, claude-3-opus)
  input_tokens          Number of input tokens
  output_tokens         Number of output tokens

options:
  --compare             Compare costs across all models
  --monthly REQUESTS    Estimate monthly costs
  --days DAYS           Number of days for monthly estimate (default: 30)
  --list                List all available models
  --provider PROVIDER   Filter by provider
  --cheapest            Find the cheapest model
  -v, --version         Show version number
```

## Python API

```python
from llm_cost_calculator import CostCalculator

calculator = CostCalculator()

# Calculate cost for specific model
estimate = calculator.calculate('gpt-4', 1000, 500)
print(f"Cost: ${estimate.total_cost:.4f}")
print(f"Tokens: {estimate.total_tokens:,}")

# Compare models
estimates = calculator.compare_models(10000, 5000)
for est in estimates[:5]:  # Top 5 cheapest
    print(f"{est.provider} {est.model}: ${est.total_cost:.4f}")

# Find cheapest option
cheapest = calculator.find_cheapest(10000, 5000)
print(f"Cheapest: {cheapest.provider} {cheapest.model}")

# Monthly estimation
monthly = calculator.estimate_monthly_cost(
    model='gpt-4',
    requests_per_day=100,
    avg_input_tokens=1000,
    avg_output_tokens=500,
    days=30
)
print(f"Monthly cost: ${monthly['total_cost']:.2f}")

# List models by provider
openai_models = calculator.list_models('OpenAI')
for model in openai_models:
    print(f"{model.model}: ${model.input_cost_per_1m}/1M input")
```

## Use Cases

**For Developers:**
- Estimate costs before building AI features
- Optimize model selection for budget constraints
- Track and forecast AI spending
- Compare providers objectively

**For Product Managers:**
- Budget AI features accurately
- Make data-driven model decisions
- Plan scaling costs
- Evaluate ROI of AI features

**For Startups:**
- Control burn rate on AI costs
- Find cost-effective alternatives
- Plan runway with AI features
- Optimize resource allocation

**For Enterprises:**
- Forecast departmental AI spend
- Implement cost controls
- Evaluate vendor pricing
- Optimize multi-model strategies

## Real-World Examples

### Example 1: Chatbot Cost Analysis
```bash
# Compare costs for typical chatbot response
llm-cost --compare 500 150

# Result: GPT-4o Mini is 90% cheaper than GPT-4
# Potential savings: $10,000+/month at scale
```

### Example 2: Document Processing
```bash
# Monthly cost for processing 1,000 documents/day
llm-cost --monthly 1000 gpt-3.5-turbo 2000 500

# Result: $75/month vs $900/month with GPT-4
```

### Example 3: Code Generation
```bash
# Find cheapest model for code generation
llm-cost --cheapest 1000 2000

# Result: Optimizes for high output token ratio
```

## Cost Optimization Tips

1. **Right-size your model**: Not every task needs GPT-4
2. **Batch requests**: Reduce per-request overhead
3. **Optimize prompts**: Fewer tokens = lower costs
4. **Cache responses**: Reuse common outputs
5. **Use streaming**: Better UX without extra cost
6. **Monitor usage**: Track costs in real-time

## Pricing Updates

Pricing data is current as of January 2026. Provider pricing may change. Always verify costs with official provider documentation for production use.

## Contributing

Contributions welcome! Help us keep pricing data current and add new models.

1. Fork the repository
2. Add/update model pricing in `calculator.py`
3. Test your changes
4. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE) for details.

## Links

- **PyPI**: https://pypi.org/project/llm-cost-calculator/
- **GitHub**: https://github.com/afterdarksys/llm-cost-calculator
- **Issues**: https://github.com/afterdarksys/llm-cost-calculator/issues
- **After Dark Systems**: https://afterdarksys.com
- **More Tools**: https://pypi.org/user/afterdarksys/

## Star Us!

If you find this tool useful, please star the repository on GitHub!

---

**Made with by [After Dark Systems](https://afterdarksys.com)**

**Check out our other production-ready tools:** https://pypi.org/user/afterdarksys/
