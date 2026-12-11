# System Architecture - Final For Full Project

Flow:
User (React) -> FastAPI -> LangGraph Orchestrator -> 6 Agents -> SK API -> PostgreSQL + pgvector + Redis

Components - Final
1. Frontend: React + TS + Tailwind - Dashboard, Workspace, Chat, Report Viewer, Doc Library, Knowledge Graph, Settings, Admin
2. Backend: FastAPI - Auth, Projects, Docs, Research, Reports
3. Orchestrator: LangGraph - State + Agent Sequence
4. Agents: Planner, Web Research, Doc Analysis, Data Analysis, Fact-Checking, Report Writing
5. Data: PostgreSQL (main) + pgvector (embeddings) + Redis (cache + queue)
6. Storage: PDF Upload -> Parse -> Chunk -> Embed

Security - Final
JWT Auth, User sirf apna data dekhega, File validation, Rate Limiting, API Key sirf .env me, Human approval before external action, Logging
