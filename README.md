# Jiaxuan Huang

M.S. Data Science, New York University (2025–2027) · B.S. Mathematics (CS specialization), UCLA

**ML engineer — production speech & LLM systems: distributed training, low-latency inference, agent infrastructure.**

[Resume](Resume_Jiaxuan_Huang.pdf) · jiaxuanhuang2003@gmail.com · [LinkedIn](https://www.linkedin.com/in/jiaxuan-huang-8b0b28382/)

## Open Source · SGLang

Contributing to [SGLang-Omni](https://github.com/sgl-project/sglang-omni), SGLang's multimodal / speech serving runtime, since Nov 2026. So far, three merged PRs — KV-cache reuse across realtime ASR refreshes, a scheduler fix for speculative decoding, and a context-budget fix for streaming Fun-ASR — plus 24 GB GPU benchmarking.

Recent pull requests and issues (updated automatically):

<!-- activity:start -->
- PR · open · [sgl-project/sglang-omni#7061](https://github.com/sgl-project/sglang-omni/pull/7061) — [Perf][MiniCPM-o] Replay MiniCPM-o 5.5 chat prefills from CUDA graphs
- PR · merged · [sgl-project/sglang-omni#6895](https://github.com/sgl-project/sglang-omni/pull/6895) — [Voxt][MLX] Add a setting that keeps Qwen3-ASR's weights in memory while the model is loaded
- issue · closed · [sgl-project/sglang-omni#6886](https://github.com/sgl-project/sglang-omni/issues/6886) — [Feature][Voxt] Keep the local speech model in memory while it is loaded
- PR · merged · [sgl-project/sglang-omni#5653](https://github.com/sgl-project/sglang-omni/pull/5653) — [Fix][Voxt] Stop a long-press recording on release when Return also finishes it
- PR · merged · [sgl-project/sglang-omni#5613](https://github.com/sgl-project/sglang-omni/pull/5613) — [Fix][SGLive] Keep the larger token limit for the screenshot executor with VISION_REASONING=none
- PR · merged · [sgl-project/sglang-omni#5610](https://github.com/sgl-project/sglang-omni/pull/5610) — [SGLive] Turn the router's thinking off on DeepSeek's hosted API (EXECUTOR_REASONING)
- PR · merged · [sgl-project/sglang-omni#5568](https://github.com/sgl-project/sglang-omni/pull/5568) — [SGLive] Add a Minesweeper test page with one provably safe cell at every step
- PR · open · [sgl-project/sglang-omni#5380](https://github.com/sgl-project/sglang-omni/pull/5380) — [Perf][MiniCPM-o] CUDA graphs for the offline audio encoder
- PR · merged · [sgl-project/sglang-omni#5228](https://github.com/sgl-project/sglang-omni/pull/5228) — [ASR Streaming][Fun-ASR] Fit realtime refreshes into the context instead of rejecting segments past ~20 s
- PR · merged · [sgl-project/sglang-omni#5222](https://github.com/sgl-project/sglang-omni/pull/5222) — [ASR Streaming][Qwen3-ASR] Reuse completed 8 s windows across realtime refreshes
<!-- activity:end -->

## Experience

- **Samsung Research America** — ML Research Intern, AI Lab (2026)
  Mixture-of-Experts streaming speech recognition on NVIDIA NeMo (first author, ICASSP 2027 submission); scaled multilingual SpeechLLM training to 30+ languages across 32 GPUs (multi-node FSDP); co-developed an LLM-as-judge ASR evaluation service adopted by multiple teams.

- **UnstableML** — Agentic AI Engineering Intern (2025–2026)
  Built the workflow execution layer of a user-in-the-loop 3D video generation agent: a state-machine engine with persistent execution state, checkpointing with resume-from-failure, idempotent retries, and tool calling with structured outputs.

- **Ricoh** — ML Engineering Intern, NLP R&D (2025)
  Multilingual ASR in production: language-ID routing across model pools, ONNX Runtime / CTranslate2 inference optimization, and a streaming FastAPI/WebSocket service on AWS with regression testing and monitoring.

- **NYU Tan Lab** — Research (2026)
  Multi-agent research-automation harness for biomedical tasks with tree-based context management.

## Selected Projects

- **[applyloop](https://github.com/jiaxuan030331/applyloop)** — my own job search run as an agent pipeline: authenticated scraping → single-writer ledger → rule-based bucketing → human-approved form filling that always stops before submit. Open source, in daily use.

- **[SubLoRA generalization bounds](https://github.com/jiaxuan030331/separated-projectors-sublora-bounds-for-llms)** — pretrained GPT-2 under extreme parameter compression (SubLoRA, <1M intrinsic dimension); stress-tested non-vacuous PAC-Bayes generalization bounds for LLMs.

- **[Multilingual ASR Router](https://github.com/jiaxuan030331/China-Multi-Lingual-ASR-System)** — Whisper encoder + language-ID routing: Mandarin/English via Kimi-Audio, dialects via finetuned Whisper; Cantonese CER ≈15% at real-time latency.

- **[ARC 2024 solver](https://github.com/jiaxuan030331/ARC2024-solution)** — Kaggle ARC Prize 2024, top 2% (25th / 1431): extended the 2020 1st-place C++ DSL solver with new transformation primitives and pybind11-bridged Python solvers.

## Skills

Python, C++, TypeScript, SQL · PyTorch, FSDP/DDP, NVIDIA NeMo, vLLM, SGLang, Hugging Face · FastAPI, Docker, Kubernetes, AWS, PostgreSQL · RAG, tool calling, LLM-as-judge evaluation
