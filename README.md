# Jiaxuan Huang

M.S. Data Science, New York University (2025–2027) · B.S. Mathematics (CS specialization), UCLA

**ML engineer — production speech & LLM systems: distributed training, low-latency inference, agent infrastructure.**

[Resume](Resume_Jiaxuan_Huang.pdf) · jiaxuanhuang2003@gmail.com · [LinkedIn](https://www.linkedin.com/in/jiaxuan-huang-8b0b28382/)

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

Python, C++, TypeScript, SQL · PyTorch, FSDP/DDP, NVIDIA NeMo, vLLM, Hugging Face · FastAPI, Docker, Kubernetes, AWS, PostgreSQL · RAG, tool calling, LLM-as-judge evaluation

![GitHub stats](https://github-readme-stats.vercel.app/api?username=jiaxuan030331&show_icons=true&hide_rank=true&card_width=420)
