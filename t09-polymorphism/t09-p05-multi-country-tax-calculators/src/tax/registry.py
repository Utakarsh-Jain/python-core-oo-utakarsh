from collections.abc import Callable

from tax.base import TaxPolicy

_registry: dict[str, type[TaxPolicy]] = {}


def register(region: str) -> Callable[[type[TaxPolicy]], type[TaxPolicy]]:
    def decorator(policy_class: type[TaxPolicy]) -> type[TaxPolicy]:
        _registry[region] = policy_class
        return policy_class

    return decorator


def get_policy(region: str) -> TaxPolicy | None:
    policy_class = _registry.get(region)
    return policy_class() if policy_class is not None else None
