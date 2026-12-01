"""Generate social network follow suggestions using sets."""

import ast


def suggest_accounts(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
    """Rank accounts by how many followed accounts follow them."""
    user_following = follows.get(user, set())
    suggestion_counts: dict[str, int] = {}

    # Check the accounts followed by each person the user follows.
    for followee in user_following:
        for account in follows.get(followee, set()):
            # Exclude the user and accounts already followed.
            if account != user and account not in user_following:
                suggestion_counts[account] = suggestion_counts.get(account, 0) + 1

    # Sort by recommendation count (highest first), then account name.
    return sorted(
        suggestion_counts.items(),
        key=lambda item: (-item[1], item[0]),
    )


if __name__ == "__main__":
    follows = ast.literal_eval(input("Enter follow data: "))
    user = input("Enter username: ")

    suggestions = suggest_accounts(follows, user)

    print("Follow suggestions:", suggestions)
