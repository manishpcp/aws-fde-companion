# AWS Forward Deployed Engineer: The Complete Engineering Handbook – Companion Code

Code, commands, diagrams and reference examples from **AWS Forward Deployed Engineer: The Complete Engineering Handbook** (December 2026 technical revision).

Start with a chapter below. Its README identifies each listing by the book section and line number. The [manifest](manifest.csv) indexes all listing extracts. The line numbers refer to `ebook.md` with SHA-256 `9E04CFD9FA96C3D88FFD71E581EDABBD8E905DF90E7BB80AA8686F18B2E53CFC`.

Clone this repository:

```bash
git clone https://github.com/manishpcp/aws-fde-companion.git
cd aws-fde-companion
```

## Running the examples

Chapters 1–24 contain the listings printed in the book. These are reference code excerpts, commands and architectural diagrams extracted from the manuscript. They are not complete standalone lab projects — Chapters 1–24 do not include Makefiles, starter/solution applications, or unit tests in this release. Use them as reference implementations alongside the book.

The runnable capstone, updated from the supplied archive, is available under [Chapter 25 lab](chapter-25-capstone/lab/README.md). Chapter 25 is the complete runnable lab with starter code, solution code, tests, Terraform and data.

Run `make setup` and `make test` from `chapter-25-capstone/lab/` for the offline suite. See its README for sandbox deployment and cleanup.

## Offline regression checks

`python -m pip install -r chapter-25-capstone/lab/requirements-dev.txt` installs the pinned test dependencies. Run `python -m pytest -q chapter-25-capstone/lab/tests` from the repository root. The suite covers grounding, eligibility, canonical-object integrity and canary probe isolation, plus concurrent duplicate request handling in the capstone.

All 7 capstone tests pass offline. No AWS resources are created and no live Bedrock requests are made during these checks.

## Lab availability

| Chapters | Lab status |
|---|---|
| 1–24 | Reference listings, commands and examples only. No complete standalone lab projects (no Makefile, starter/solution applications, or unit tests). |
| 25 | Complete runnable capstone lab at `chapter-25-capstone/lab/`. |

## Chapters

1. [What an FDE does](chapter-01-fde-role/README.md)
2. [The engagement lifecycle](chapter-02-engagement-lifecycle/README.md)
3. [Discovery and scoping](chapter-03-discovery-scoping/README.md)
4. [The FDE workbench on AWS](chapter-04-aws-workbench/README.md)
5. [Foundation models on Bedrock](chapter-05-bedrock-models/README.md)
6. [Prompt and context engineering](chapter-06-prompt-context/README.md)
7. [Retrieval augmented generation](chapter-07-rag/README.md)
8. [Customer data and the semantic layer](chapter-08-semantic-layer/README.md)
9. [Agent design](chapter-09-agent-design/README.md)
10. [Tools and MCP](chapter-10-tools-mcp/README.md)
11. [Running agents in production](chapter-11-production-agents/README.md)
12. [Multi-agent orchestration](chapter-12-multi-agent-orchestration/README.md)
13. [Identity and access for agents](chapter-13-identity-access/README.md)
14. [Guardrails and policy](chapter-14-guardrails-policy/README.md)
15. [Evaluation](chapter-15-evaluation/README.md)
16. [Compliance and responsible AI](chapter-16-compliance-responsible-ai/README.md)
17. [Enterprise integration](chapter-17-enterprise-integration/README.md)
18. [Delivery pipelines](chapter-18-delivery-pipelines/README.md)
19. [Observability and incidents](chapter-19-observability-incidents/README.md)
20. [AI cost engineering](chapter-20-cost-engineering/README.md)
21. [Prototypes and demos](chapter-21-prototypes-demos/README.md)
22. [Influencing stakeholders](chapter-22-stakeholder-influence/README.md)
23. [Handover and adoption](chapter-23-handover-adoption/README.md)
24. [The FDE career](chapter-24-fde-career/README.md)
25. [Capstone: returns processing, two-week deployment from interview to handover](chapter-25-capstone/README.md)

## Support

Report issues, corrections and feedback by opening an issue at [https://github.com/manishpcp/aws-fde-companion/issues](https://github.com/manishpcp/aws-fde-companion/issues). Include the chapter, listing ID or file path, companion revision, tool versions and a scrubbed error message.

## Licence

Companion code is licensed under the [MIT License](LICENSE). The ebook manuscript is copyright © 2026 Manish Kumar, all rights reserved.
