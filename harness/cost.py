"""Calculates what each call to the model costs."""

from anthropic.types import Usage

# Claude Haiku 5.5, in dollars per million tokens: (input, output).
NORMAL_PRICE = (0.10, 0.50)
LONG_PROMPT_PRICE = (0.50, 2.50)
LONG_PROMPT_TOKENS = 100_000


def cost_in_dollars(usage: Usage) -> float:
    is_long = usage.input_tokens > LONG_PROMPT_TOKENS
    input_price, output_price = LONG_PROMPT_PRICE if is_long else NORMAL_PRICE
    total = usage.input_tokens * input_price + usage.output_tokens * output_price
    return total / 1_000_000
