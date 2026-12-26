# Chapter 11: Running agents in production

These are listings from the ebook. Use the chapter for context and dependencies. Some snippets need code or AWS resources from the original lab.

| Listing | Book section | Lines | File |
|---|---|---|---|
| ch11-01 | 11.1 Concept: sessions, isolation, memory and scaling / The path of one request | 5006-5022 | [diagrams/chapter-flow.mmd](diagrams/chapter-flow.mmd) |
| ch11-02 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 1: configure | 5097-5098 | [commands.md](commands.md#listing-02) |
| ch11-03 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 2: set up and test the rules | 5106-5107 | [commands.md](commands.md#listing-03) |
| ch11-04 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 3: implement memory | 5117-5135 | [python/load-memory-history.py](python/load-memory-history.py) |
| ch11-05 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 3: implement memory | 5141-5160 | [python/save-and-recall-memory.py](python/save-and-recall-memory.py) |
| ch11-06 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 4: read the entry point | 5170-5192 | [python/runtime-entrypoint.py](python/runtime-entrypoint.py) |
| ch11-07 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 4: read the entry point | 5200-5206 | [python/fragments/claim-write-guard.py.txt](python/fragments/claim-write-guard.py.txt) |
| ch11-08 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 5: review the infrastructure | 5214-5248 | [terraform/agent-runtime.hcl](terraform/agent-runtime.hcl) |
| ch11-09 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 6: package and deploy | 5258-5259 | [commands.md](commands.md#listing-09) |
| ch11-10 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 6: package and deploy | 5265-5269 | [build-examples/arm64-build.mk](build-examples/arm64-build.mk) |
| ch11-11 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 7: run the demonstration | 5277-5277 | [commands.md](commands.md#listing-11) |
| ch11-12 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 7: run the demonstration | 5285-5287 | [python/sdk-retry-configuration.py](python/sdk-retry-configuration.py) |
| ch11-13 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Expected result | 5295-5305 | [reference.md](reference.md#listing-13) |
| ch11-14 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 8: inspect what was stored | 5317-5325 | [commands.md](commands.md#listing-14) |
| ch11-15 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Cleanup | 5346-5346 | [commands.md](commands.md#listing-15) |
