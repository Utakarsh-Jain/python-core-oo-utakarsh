# T05-P04 - Payment Provider Loader from Configuration

## Description
Dynamically loads payment providers based on configuration.

## Features
- Razorpay and Stripe providers
- Dynamic imports using importlib
- Custom ProviderNotFoundError
- Available provider listing

## Run

```powershell
$env:PYTHONPATH = "src"
uv run --active python -c "from payments import get_provider; config = {'provider': 'razorpay'}; print(get_provider(config['provider']).charge(500))"
uv run --active python -c "from payments import get_provider; print(get_provider('paypal').charge(500))"