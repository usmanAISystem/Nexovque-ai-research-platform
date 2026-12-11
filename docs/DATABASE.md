# Database Design - Final Base
DB: PostgreSQL + pgvector

Tables - Milestone 1 Me Ye 7, Aage Isi Me Add Honge
1. users: id UUID PK, name, email unique, password_hash, role user/admin, created_at
2. research_projects: id UUID PK, user_id FK, title, question, status draft/running/done, created_at
3. documents: id UUID PK, project_id FK, file_name, file_path, file_size
4. document_chunks: id UUID PK, document_id FK, chunk_text, chunk_index, embedding vector(1536)
5. agent_runs: id UUID PK, project_id FK, agent_name, input_text, output_text, status
6. reports: id UUID PK, project_id FK, executive_summary, findings, insights, limitations
7. sources: id UUID PK, report_id FK, title, url, source_type web/pdf

Future Tables - Milestone 4-8 Me Isi File Me Add Honge
- knowledge_nodes, knowledge_edges (Knowledge Graph)
- subscriptions, usage_logs (Billing + Admin)
- comments, project_members (Permissions)

Relations
1 User -> Many Projects | 1 Project -> Many Docs, Reports | 1 Doc -> Many Chunks | 1 Report -> Many Sources
