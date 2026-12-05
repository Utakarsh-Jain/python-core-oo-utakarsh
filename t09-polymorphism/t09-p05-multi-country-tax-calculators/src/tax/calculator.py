from money import Money

from tax.registry import get_policy


class UnknownRegionError(ValueError):
    pass


def tax_for(region: str, amount: Money) -> Money:
    policy = get_policy(region)

    if policy is None:
        raise UnknownRegionError(f"Unknown tax region: {region}")

    return policy.calculate(amount)
