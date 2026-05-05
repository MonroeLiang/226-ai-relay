# 226·AI — Enterprise AI Model Gateway

> **Production-grade unified API for Claude · GPT · Gemini.**
> Pay in CNY, native protocol pass-through, multi-upstream redundancy.
> 22% margin over Anthropic / OpenAI / Google official prices.

[**🌐 Live → 226-ai.com**](https://226-ai.com)  ·  [📚 Docs](https://docs.226-ai.com)  ·  [🎛 Console](https://console.226-ai.com)  ·  [📊 Status](https://status.226-ai.com)

[![Status](https://img.shields.io/badge/status-public_beta-orange)]() [![Models](https://img.shields.io/badge/models-Claude_·_GPT_·_Gemini-blue)]() [![Uptime](https://img.shields.io/badge/uptime-99.95%25-green)](https://status.226-ai.com)

---

## Why 226·AI

A unified API gateway that solves three problems for developers in China and beyond:

1. **Anthropic API doesn't accept Chinese cards / direct user access** — we accept 支付宝 / 微信 / USDT, ¥1 = $1 quota (1:1).
2. **Single-upstream services drop the ball** — we route across **3 upstream providers** (Claude Max OAuth → Anthropic API → commercial relay) with automatic failover, so a single rate-limit or ban doesn't kill your app.
3. **Standard relays inflate token counts and pad system prompts** — we're transparent: charges are calculated against Anthropic / OpenAI / Google **official published rates × 1.22** (22% margin covers ops). No hidden multipliers.

## Quick Start

### Claude Code CLI (Anthropic native)
```bash
export ANTHROPIC_BASE_URL=https://api.226-ai.com
export ANTHROPIC_AUTH_TOKEN=sk-...   # from console.226-ai.com → Tokens
claude "refactor this function to be testable"
```
> ⚠️ **Don't append `/v1` to BASE_URL** — Claude Code auto-appends `/v1/messages`.

### Cursor / OpenAI-compatible clients
```
Settings → Models → OpenAI API Key
  Base URL:  https://api.226-ai.com/v1
  API Key:   sk-...
```
Models available: `claude-sonnet-4-6`, `claude-opus-4-7`, `claude-haiku-4-5-20251001`, `gemini-3-flash`, ...

### Python (OpenAI SDK)
```python
from openai import OpenAI
client = OpenAI(
    base_url="https://api.226-ai.com/v1",
    api_key="sk-...",
)
resp = client.chat.completions.create(
    model="claude-sonnet-4-6",
    messages=[{"role": "user", "content": "Hello"}],
    stream=True,
)
for chunk in resp:
    print(chunk.choices[0].delta.content, end="")
```

### curl (Anthropic native)
```bash
curl https://api.226-ai.com/v1/messages \
  -H "x-api-key: sk-..." \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model":"claude-sonnet-4-6","max_tokens":1024,"messages":[{"role":"user","content":"Hello"}]}'
```

See [`examples/`](./examples/) for more SDKs.

---

## Pricing

All prices are **CNY per 1M tokens**. Charges = Anthropic / OpenAI / Google official price × 1.22.

| Model | Input | Output | vs Direct Anthropic |
|---|---|---|---|
| `claude-sonnet-4-6` | ¥3.66 | ¥18.30 | +22% |
| `claude-opus-4-7` | ¥18.30 | ¥91.50 | +22% |
| `claude-haiku-4-5-20251001` | ¥0.30 | ¥1.52 | +22% |
| `gemini-3-flash` | ~¥0.30 | ~¥1.50 | +22% |
| `claude-sonnet-4-5-20250929` (legacy) | ¥3.00 | ¥15.00 | parity |

**Hidden cost reductions** — long-context and multi-turn conversations route through Tokyo Max OAuth + native prompt cache, **actually paying 30~50% less than table prices** on real workloads.

| New users | Reward |
|---|---|
| Sign-up bonus | ¥10 trial quota |
| Daily check-in | ¥0.20 / day |
| Successful invitation | ¥10 to inviter + ¥5 to invitee |
| Invitee's lifetime spend | 5% commission to inviter |

[Full pricing & model list →](https://docs.226-ai.com/04-models-pricing)

---

## Supported Clients

✅ Claude Code CLI · Cursor · Cline · Aider · Continue · Cherry Studio · Zed
✅ openai-python · openai-node · anthropic-python · anthropic-typescript
✅ LangChain · LlamaIndex · LiteLLM · OpenRouter Proxy
✅ Custom HTTP clients (any language)

Both `OpenAI` (`/v1/chat/completions`) and `Anthropic` (`/v1/messages`) protocols are pass-through. No adapter, no protocol surgery.

---

## Architecture

```
                         CDN (Cloudflare)
                                ↓
                          Caddy (TLS, gzip)
                                ↓
                    new-api (gateway, routing, billing)
                                ↓
        ┌───────────────────┬──────────────────────┐
        ↓ priority 15       ↓ priority 12          ↓ priority 10
  Tokyo Max OAuth       LingyaAI/standby      OpusClaw commercial
  (Claude $200/mo)      (commercial 1:1)      (commercial 5x discount)
        ↓
   Residential IP exit (Tokyo Chiba ISP)
        ↓
   api.anthropic.com
```

- **Multi-upstream redundancy**: a failure on any single channel auto-falls-back. Tokyo Max + commercial backup means even if Anthropic rate-limits one OAuth account, the next request just routes through the commercial channel.
- **Pricing stability**: your charge is fixed against published rates regardless of which upstream served the request.
- **Real-time monitoring**: Uptime Kuma probes every 5 min, status page at [status.226-ai.com](https://status.226-ai.com).

---

## FAQ

**Is this a proxy or a wrapper?**
Pass-through proxy. We don't modify your prompts, system messages, tools, or response content. Only routing and billing happen at our layer.

**How is this different from LingyaAI / OpenRouter?**
Price-parity with LingyaAI, ~30% cheaper than OpenRouter. The unique value is **routing intelligence** — Tokyo Max OAuth as primary means real workloads (long context + multi-turn) actually pay 30~50% less than table prices because of native Anthropic prompt cache.

**Do you support Claude's prompt caching?**
Yes, fully native. `cache_control` markers pass through to Anthropic and you get the standard 90% input cost reduction on cache hits.

**Will my API key get rate-limited?**
You're sharing the Tokyo Max account's rate-limit budget across other paying users, but our routing layer will automatically failover to the commercial channel when Max hits its limit, with no perceptible interruption to your client. Sustained high-QPS workloads should consider the Enterprise tier.

**What happens to in-flight requests if your service goes down?**
Each subdomain (api / console / docs / status) is independently deployed. The API gateway itself is on a single VPS today (Singapore). We're rolling out a second region for HA in Q3 2026.

**Is the underlying Anthropic OAuth account legitimate?**
Yes — registered and paid by us directly via anthropic.com (no Google Play, no resale). [More on our org architecture](https://docs.226-ai.com/04-models-pricing).

---

## Roadmap

- [x] Public landing site & docs (May 2026)
- [x] Email-based registration with invite rewards
- [x] Multi-upstream Claude routing (Tokyo Max + commercial)
- [x] Real-time billing transparency
- [ ] OpenAI / GPT-* channels (waiting on funded account)
- [ ] Codex Plus OAuth (separate VPS, Q2 2026)
- [ ] Gemini Pro OAuth (separate VPS, Q2 2026)
- [ ] Multi-region HA (Q3 2026)
- [ ] Native streaming heartbeat (avoid CF 100s long-tail timeout)

---

## Support

- 📧 Email: hello@226-ai.com / sales@226-ai.com / support@226-ai.com
- 💬 Telegram: [@twoTwoSixAI](https://t.me/twoTwoSixAI)
- 🐛 Issues: [GitHub Issues](https://github.com/MonroeLiang/226-ai-relay/issues)

---

## License

This repository contains documentation, integration examples, and architecture notes for the 226·AI service. Service code itself is proprietary.

Examples in `/examples/` are MIT-licensed — copy and use freely.

---

**226·AI** — built by developers, for developers. ¥1 充值 = $1 quota，开发者愿意为透明买单。
