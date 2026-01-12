"""Core cost calculation functionality for LLM APIs."""

from dataclasses import dataclass
from typing import Dict, List, Optional
import re


@dataclass
class ModelPricing:
    """Pricing information for an LLM model."""
    provider: str
    model: str
    input_cost_per_1m: float  # Cost per 1M input tokens
    output_cost_per_1m: float  # Cost per 1M output tokens
    context_window: int  # Maximum context window size


@dataclass
class CostEstimate:
    """Cost estimate for LLM API usage."""
    model: str
    provider: str
    input_tokens: int
    output_tokens: int
    total_tokens: int
    input_cost: float
    output_cost: float
    total_cost: float

    def __str__(self):
        return (f"{self.provider} {self.model}: "
                f"${self.total_cost:.4f} "
                f"({self.input_tokens:,} in + {self.output_tokens:,} out = {self.total_tokens:,} tokens)")


class CostCalculator:
    """Calculator for LLM API costs across multiple providers."""

    # Pricing data (as of January 2026)
    PRICING_DATA = {
        # OpenAI GPT-4
        'gpt-4-turbo': ModelPricing('OpenAI', 'GPT-4 Turbo', 10.00, 30.00, 128000),
        'gpt-4': ModelPricing('OpenAI', 'GPT-4', 30.00, 60.00, 8192),
        'gpt-4-32k': ModelPricing('OpenAI', 'GPT-4 32K', 60.00, 120.00, 32768),

        # OpenAI GPT-3.5
        'gpt-3.5-turbo': ModelPricing('OpenAI', 'GPT-3.5 Turbo', 0.50, 1.50, 16385),
        'gpt-3.5-turbo-16k': ModelPricing('OpenAI', 'GPT-3.5 Turbo 16K', 1.00, 2.00, 16385),

        # OpenAI GPT-4o
        'gpt-4o': ModelPricing('OpenAI', 'GPT-4o', 5.00, 15.00, 128000),
        'gpt-4o-mini': ModelPricing('OpenAI', 'GPT-4o Mini', 0.15, 0.60, 128000),

        # Anthropic Claude
        'claude-3-opus': ModelPricing('Anthropic', 'Claude 3 Opus', 15.00, 75.00, 200000),
        'claude-3-sonnet': ModelPricing('Anthropic', 'Claude 3 Sonnet', 3.00, 15.00, 200000),
        'claude-3-haiku': ModelPricing('Anthropic', 'Claude 3 Haiku', 0.25, 1.25, 200000),
        'claude-3.5-sonnet': ModelPricing('Anthropic', 'Claude 3.5 Sonnet', 3.00, 15.00, 200000),

        # Google Gemini
        'gemini-pro': ModelPricing('Google', 'Gemini Pro', 0.50, 1.50, 32760),
        'gemini-pro-vision': ModelPricing('Google', 'Gemini Pro Vision', 0.50, 1.50, 16384),
        'gemini-1.5-pro': ModelPricing('Google', 'Gemini 1.5 Pro', 3.50, 10.50, 2000000),
        'gemini-1.5-flash': ModelPricing('Google', 'Gemini 1.5 Flash', 0.35, 1.05, 1000000),

        # Mistral AI
        'mistral-small': ModelPricing('Mistral', 'Mistral Small', 1.00, 3.00, 32000),
        'mistral-medium': ModelPricing('Mistral', 'Mistral Medium', 2.70, 8.10, 32000),
        'mistral-large': ModelPricing('Mistral', 'Mistral Large', 4.00, 12.00, 32000),

        # Meta Llama (via cloud providers - example pricing)
        'llama-3-70b': ModelPricing('Meta', 'Llama 3 70B', 0.90, 0.90, 8192),
        'llama-3-8b': ModelPricing('Meta', 'Llama 3 8B', 0.20, 0.20, 8192),
    }

    def __init__(self):
        """Initialize calculator with current pricing data."""
        self.pricing = self.PRICING_DATA

    def list_models(self, provider: Optional[str] = None) -> List[ModelPricing]:
        """List available models, optionally filtered by provider."""
        models = list(self.pricing.values())
        if provider:
            models = [m for m in models if m.provider.lower() == provider.lower()]
        return sorted(models, key=lambda x: (x.provider, x.input_cost_per_1m))

    def get_providers(self) -> List[str]:
        """Get list of supported providers."""
        return sorted(list(set(m.provider for m in self.pricing.values())))

    def calculate(
        self,
        model: str,
        input_tokens: int,
        output_tokens: int
    ) -> CostEstimate:
        """
        Calculate cost for a given model and token usage.

        Args:
            model: Model identifier (e.g., 'gpt-4', 'claude-3-opus')
            input_tokens: Number of input tokens
            output_tokens: Number of output tokens

        Returns:
            CostEstimate with detailed cost breakdown

        Raises:
            ValueError: If model is not found
        """
        # Normalize model name
        model_key = model.lower().strip()

        if model_key not in self.pricing:
            available = ', '.join(self.pricing.keys())
            raise ValueError(f"Model '{model}' not found. Available models: {available}")

        pricing = self.pricing[model_key]

        # Calculate costs (divide by 1,000,000 since pricing is per 1M tokens)
        input_cost = (input_tokens / 1_000_000) * pricing.input_cost_per_1m
        output_cost = (output_tokens / 1_000_000) * pricing.output_cost_per_1m
        total_cost = input_cost + output_cost
        total_tokens = input_tokens + output_tokens

        return CostEstimate(
            model=pricing.model,
            provider=pricing.provider,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=total_tokens,
            input_cost=input_cost,
            output_cost=output_cost,
            total_cost=total_cost
        )

    def calculate_batch(
        self,
        model: str,
        requests: List[tuple]
    ) -> List[CostEstimate]:
        """
        Calculate costs for multiple requests.

        Args:
            model: Model identifier
            requests: List of (input_tokens, output_tokens) tuples

        Returns:
            List of CostEstimate objects
        """
        return [self.calculate(model, inp, out) for inp, out in requests]

    def compare_models(
        self,
        input_tokens: int,
        output_tokens: int,
        models: Optional[List[str]] = None
    ) -> List[CostEstimate]:
        """
        Compare costs across multiple models for the same usage.

        Args:
            input_tokens: Number of input tokens
            output_tokens: Number of output tokens
            models: List of model identifiers (if None, compares all models)

        Returns:
            List of CostEstimate objects sorted by total cost
        """
        if models is None:
            models = list(self.pricing.keys())

        estimates = []
        for model in models:
            try:
                estimate = self.calculate(model, input_tokens, output_tokens)
                estimates.append(estimate)
            except ValueError:
                # Skip invalid models
                pass

        return sorted(estimates, key=lambda x: x.total_cost)

    def estimate_monthly_cost(
        self,
        model: str,
        requests_per_day: int,
        avg_input_tokens: int,
        avg_output_tokens: int,
        days: int = 30
    ) -> Dict:
        """
        Estimate monthly costs based on usage patterns.

        Args:
            model: Model identifier
            requests_per_day: Average number of requests per day
            avg_input_tokens: Average input tokens per request
            avg_output_tokens: Average output tokens per request
            days: Number of days in billing period (default 30)

        Returns:
            Dictionary with cost breakdown
        """
        # Calculate single request cost
        single_request = self.calculate(model, avg_input_tokens, avg_output_tokens)

        # Scale to monthly
        total_requests = requests_per_day * days
        daily_cost = single_request.total_cost * requests_per_day
        total_cost = daily_cost * days

        total_input_tokens = avg_input_tokens * total_requests
        total_output_tokens = avg_output_tokens * total_requests
        total_tokens = total_input_tokens + total_output_tokens

        return {
            'model': single_request.model,
            'provider': single_request.provider,
            'period_days': days,
            'requests_per_day': requests_per_day,
            'total_requests': total_requests,
            'avg_input_tokens': avg_input_tokens,
            'avg_output_tokens': avg_output_tokens,
            'cost_per_request': single_request.total_cost,
            'daily_cost': daily_cost,
            'total_cost': total_cost,
            'total_input_tokens': total_input_tokens,
            'total_output_tokens': total_output_tokens,
            'total_tokens': total_tokens,
        }

    def find_cheapest(
        self,
        input_tokens: int,
        output_tokens: int,
        provider: Optional[str] = None,
        min_context_window: Optional[int] = None
    ) -> CostEstimate:
        """
        Find the cheapest model for given usage.

        Args:
            input_tokens: Number of input tokens
            output_tokens: Number of output tokens
            provider: Optional provider filter
            min_context_window: Minimum required context window

        Returns:
            CostEstimate for the cheapest model
        """
        models = self.list_models(provider)

        if min_context_window:
            models = [m for m in models if m.context_window >= min_context_window]

        if not models:
            raise ValueError("No models match the specified criteria")

        estimates = self.compare_models(input_tokens, output_tokens, [m.model.lower().replace(' ', '-') for m in models])

        return estimates[0] if estimates else None
