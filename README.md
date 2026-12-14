<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="natan nobre: AI engineering, learning in public" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

I'm a computer engineer in Brazil and a founding engineer at [StationZero](https://stationzero.ai), an AI deployment company for retail and e-commerce. I work in three roles at once: **software engineer** on the core platform, **forward deployed engineer** inside client operations, and **AI engineer** on the agents and the systems that run them. Moving between them is how I make product, design and architecture decisions: what I see inside a client's operation decides what goes into the platform. I write about what I learn at [natannobre.com](https://natannobre.com).

### What I've been working on
- **Agent platform**, *as one of the engineers on the team:* the product where companies create, configure and talk to their AI agents, with chat on WhatsApp, Slack and Telegram, third-party integrations, scheduled routines, billing and usage tracking.
- **Agent runtime**, *as one of the engineers on the team:* each company's agents run isolated, with their own memory, routines and tools, extended through plugins. My part included moving agents to a new native harness, reversibly, without losing memory, routines or channel history.
- **Procedures:** a business process described in a conversation becomes a governed procedure, approved once by a person and then executed by the agent on any channel.
- **Deterministic workflows for agents:** durable workflows for each client, versioned in the client's own repository. Unlike n8n or Node-RED, they run as tool calls: the agent sees each workflow as one more tool it can call, and every execution keeps a history and a map.
- **Software Factory**, *as one of the engineers on the team, in progress:* coding agents that pick up tasks from the backlog and deliver pull requests ready for review, asking a person only when they are blocked. I've built much of the cloud architecture, testing how it should run before it existed, and the orchestration between the implementer, orchestrator and judge agents, including which steps of the pipeline stay deterministic and which are left to the agents.
- **Harness for coding agents:** a meta-repository that gives every coding session the same map: shared instructions and skills for Claude Code and Codex, worktrees created deterministically by a CLI, each with its own isolated environment, and merge rules that check the evidence on the exact commit. On top of it, a task board where an orchestrator agent plans, delegates and verifies the work. An article about the meta-repository is coming soon on my site.
- **Observability with privacy:** logs and metrics across the platform, with secrets and private content filtered out, and read-only access for agents.

### Latest writing
<!-- latest-writing:start -->
- [Reversibility is a good test for agent autonomy](https://natannobre.com/notes/reversibility-is-a-good-test-for-agent-autonomy/) · note
- [How a meta-repository improves your coding sessions](https://natannobre.com/blog/how-a-meta-repository-improves-your-coding-sessions/) · article
- [Agents keep rediscovering their own environment](https://natannobre.com/notes/agents-keep-rediscovering-their-environment/) · note
- [I deleted my process skills and started from zero](https://natannobre.com/notes/i-deleted-my-process-skills-and-started-from-zero/) · note
- [From prompt to response: explaining LLMs](https://natannobre.com/blog/from-prompt-to-response/) · article
<!-- latest-writing:end -->

### Toolbox
**AI engineering** · `LLMs` `agents` `multi-agent orchestration` `tool calling` `MCP` `RAG` `context engineering` `evals` `agent harnesses` `Claude Code` `Codex` `OpenClaw`<br>
**Software engineering** · `system design` `distributed systems` `durable workflows` `multi-tenant SaaS` `API design` `observability` `code review`<br>
**Stack** · `Ruby on Rails` `TypeScript` `React` `Python` `PostgreSQL` `Redis` `Temporal`<br>
**Cloud & infra** · `AWS` `GCP` `Cloudflare` `Heroku` `Docker` `Linux` `Grafana` `OpenTelemetry`

### Elsewhere
[natannobre.com](https://natannobre.com) · [LinkedIn](https://www.linkedin.com/in/natan-nobre-chaves-96a847212) · point your LLM at [natannobre.com/llms.txt](https://natannobre.com/llms.txt)
