# OpenAI API vs ChatGPT Go - Important Information

## Key Difference

**ChatGPT Go subscription** is NOT the same as **OpenAI API credits**.

### ChatGPT Go
- Subscription for using ChatGPT web interface (chat.openai.com)
- Does NOT provide API access
- Cannot be used for API calls
- Monthly subscription fee

### OpenAI API
- Separate service for programmatic access
- Requires API key and separate billing
- Pay-as-you-go pricing
- Credits must be added separately at: https://platform.openai.com/account/billing

## How to Get OpenAI API Access

1. Go to https://platform.openai.com/
2. Sign up or log in (can use same account as ChatGPT)
3. Go to Account → Billing
4. Add payment method and credits
5. Get your API key from: https://platform.openai.com/api-keys
6. Add the API key to `backend/.env` as `OPENAI_API_KEY`

## Pricing

- **gpt-4o-mini** (used in SmartFlow AI): ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- Very affordable for playlist arrangement tasks
- Example: Arranging a 20-track playlist costs ~$0.001-0.01

## Current Status

Your ChatGPT Go subscription does NOT provide API access. You need to:
1. Add credits to your OpenAI account (separate from ChatGPT Go)
2. Or use local Ollama as an alternative (free, but requires local setup)

