"""Back-of-the-envelope capacity, latency concurrency, and unit-economics math."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Load:
    """Traffic, token, latency, cache, and pricing assumptions for capacity planning."""

    users: int = 10_000
    daily_active_share: float = 0.2
    questions_per_active_user: float = 5
    peak_hour_share: float = 0.15
    burst_factor: float = 5
    input_tokens: int = 3_000
    output_tokens: int = 500
    model_seconds: float = 2.0
    cache_hit_share: float = 0.0
    price_input_per_million: float = 0.3
    price_output_per_million: float = 2.5


def estimate(load: Load) -> dict[str, float]:
    """Compute daily traffic, concurrency (Little's law), token volume, and model cost."""
    # Total questions per day = total users * fraction active daily * questions per active user.
    questions = load.users * load.daily_active_share * load.questions_per_active_user
    # Peak-hour arrival rate = (daily questions * share in busiest hour) / 3600 seconds.
    peak = questions * load.peak_hour_share / 3600
    # Short-term burst arrival rate = peak rate * burst multiplier.
    burst = peak * load.burst_factor
    # Only cache misses reach the chat model.
    calls = questions * (1 - load.cache_hit_share)
    # Daily token volume = model calls * average tokens per call.
    input_tokens = calls * load.input_tokens
    output_tokens = calls * load.output_tokens
    # Daily model bill = (tokens / 1,000,000) * per-million token price.
    cost_day = (
        input_tokens * load.price_input_per_million
        + output_tokens * load.price_output_per_million
    ) / 1_000_000
    return {
        "questions_per_day": questions,
        "average_per_second": questions / 86_400,
        "peak_per_second": peak,
        "burst_per_second": burst,
        # Little's law: concurrent requests in flight = arrival rate * average service time.
        "model_calls_in_flight": burst * (1 - load.cache_hit_share) * load.model_seconds,
        "input_tokens_per_day": input_tokens,
        "output_tokens_per_day": output_tokens,
        "model_cost_per_day": cost_day,
        "model_cost_per_month": cost_day * 30,
    }


def price_per_user(
    model_month: float,
    fixed_month: float,
    users: int,
    gross_margin: float,
) -> dict[str, float]:
    """Return monthly cost per user and target price per user for a given gross margin."""
    if users <= 0:
        raise ValueError("users must be positive")
    if not (0 <= gross_margin < 1):
        raise ValueError("gross_margin must be in [0, 1)")
    # Unit cost spreads both variable model spend and fixed infra spend across all users.
    cost = (model_month + fixed_month) / users
    # Price = cost / (1 - gross_margin) so that (price - cost) / price == gross_margin.
    return {
        "cost_per_user": cost,
        "price_per_user": cost / (1 - gross_margin),
    }
