# AWS Forward Deployed Engineer companion code

Code, commands, diagrams and reference examples from **AWS Forward Deployed Engineer: A Complete Guide**.

Start with a chapter below. Its README identifies each listing by the book section and line
number. The [manifest](manifest.csv) indexes all 380 listings. The line numbers refer to
`ebook.md` with SHA-256 `F0C081EAAD9D7AA24E41A1E101F183408800FE93AC28E96DF48D3A008D6EEDBB`.

## Running the examples

Chapters 1-24 contain the listings printed in the book. A Python listing can depend on imports,
helpers or fixtures described in its chapter. Context-dependent fragments use `.py.txt`.
Terraform excerpts use `.hcl` so Terraform does not load them as deployable configurations.
Read through the commands in `commands.md` before running them. AWS steps can create billable resources.

The runnable capstone, updated from the supplied archive, is available under [Chapter 25 lab](chapter-25-capstone/lab/README.md).
Run `make setup` and `make test` from that lab directory for the offline suite.
See its README for sandbox deployment and cleanup.

## Offline regression checks

`python -m pip install -r chapter-25-capstone/lab/requirements-dev.txt` installs the pinned test dependencies. Run `python -m pytest -q chapter-25-capstone/lab/tests` from the repository root. The suite covers grounding, eligibility, canonical-object integrity and canary probe isolation, plus concurrent duplicate request handling in the capstone.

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
