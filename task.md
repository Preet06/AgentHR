# AgentHR Project Tasks

## 🟦 EPIC 0 — Platform & Infrastructure
- [x] JIRA-0.1: Initialize FastAPI Backend
    - [x] FastAPI app starts
    - [x] /health returns 200
- [x] JIRA-0.2: Dockerize FastAPI Application
    - [x] Dockerfile and .dockerignore created
    - [x] Env-based configuration implemented with Pydantic Settings
- [ ] JIRA-0.3: Setup Azure Container Registry (ACR)
    - [ ] Docker image pushed to ACR
- [ ] JIRA-0.4: Deploy Backend to Azure Container Apps
    - [ ] Public endpoint available
    - [ ] Health check passes

## 🟦 EPIC 1 — Azure Data Layer
- [ ] JIRA-1.1: Provision Azure PostgreSQL
    - [ ] Azure PostgreSQL running
    - [ ] Network secured
- [ ] JIRA-1.2: Create Database Schema
    - [ ] Tables created: candidates, call_attempts, hr_responses
- [ ] JIRA-1.3: Database Integration in FastAPI
    - [ ] CRUD operations working
- [ ] JIRA-1.4: Secure Secrets with Azure Key Vault
    - [ ] No secrets in code or repo

## 🟦 EPIC 2 — Candidate Management
- [ ] JIRA-2.1: Create Candidate API
    - [ ] POST /candidates works
    - [ ] Status defaults to new
- [ ] JIRA-2.2: List & Filter Candidates
    - [ ] Pagination
    - [ ] Filter by status

## 🟦 EPIC 3 — Telephony Integration
- [ ] JIRA-3.1: Configure Telephony Provider
    - [ ] Twilio / Exotel configured
- [ ] JIRA-3.2: Initiate Outbound Call
    - [ ] Candidate phone rings
    - [ ] Call attempt stored
- [ ] JIRA-3.3: Telephony Webhook Handling
    - [ ] Call status updated (answered, missed, busy)

## 🟦 EPIC 4 — Agentic AI (LangGraph)
- [ ] JIRA-4.1: Define HR Agent State
    - [ ] State includes candidate_id, answers, call_status, callback_time
- [ ] JIRA-4.2: LangGraph Skeleton
    - [ ] Graph executes start → end
- [ ] JIRA-4.3: HR Question Flow
    - [ ] Agent asks: Total Experience, Current CTC, Expected CTC, Last Working Day
    - [ ] Answers saved

## 🟦 EPIC 5 — Guardrails & Safety
- [ ] JIRA-5.1: LLM Output Guardrails (NSFW)
    - [ ] All LLM outputs validated
    - [ ] Unsafe content blocked or replaced
- [ ] JIRA-5.2: Candidate Input Safety
    - [ ] Abusive / NSFW input handled safely

## 🟦 EPIC 6 — Voice Interaction
- [ ] JIRA-6.1: Text-to-Speech Integration
    - [ ] HR questions spoken on call
- [ ] JIRA-6.2: Speech-to-Text Integration
    - [ ] Candidate speech converted to text

## 🟦 EPIC 7 — Agent Decision Logic
- [ ] JIRA-7.1: Detect Callback Intent
    - [ ] “Call me later” detected
    - [ ] Datetime extracted
- [ ] JIRA-7.2: Schedule Callback Using Azure
    - [ ] Callback triggered at correct time

## 🟦 EPIC 8 — Email Fallback
- [ ] JIRA-8.1: Missed Call Email Notification
    - [ ] Email sent after missed call
    - [ ] Status updated

## 🟦 EPIC 9 — Logging & Observability
- [ ] JIRA-9.1: Structured Application Logging
    - [ ] JSON logs with candidate_id, call_id, agent_node
- [ ] JIRA-9.2: Azure Application Insights Integration
    - [ ] Logs & traces visible in Azure
- [ ] JIRA-9.3: Agent Decision Logging
    - [ ] Each LangGraph node logs: input state, decision, output state

## 🟦 EPIC 10 — Reliability & Security
- [ ] JIRA-10.1: Call Retry Policy
    - [ ] Max 3 retries
    - [ ] Exponential backoff
- [ ] JIRA-10.2: PII Protection
    - [ ] Phone numbers encrypted
    - [ ] Logs masked

## 🟦 EPIC 11 — Synthetic Data
- [ ] JIRA-11.1: Define Synthetic Data Schema
    - [ ] No real PII
    - [ ] Covers candidate + HR data
- [ ] JIRA-11.2: Synthetic Data Generator
    - [ ] Faker-based
    - [ ] Seeded & deterministic
- [ ] JIRA-11.3: Populate Test DB with Synthetic Data
    - [ ] Only non-prod DB affected
- [ ] JIRA-11.4: Synthetic Call Flow Simulation
    - [ ] Simulate answered, missed, callback

## 🟦 EPIC 12 — CI/CD (Azure)
- [ ] JIRA-12.1: CI Pipeline Setup
    - [ ] Pipeline triggers on PR
    - [ ] Docker build executed
- [ ] JIRA-12.2: Run Unit Tests with Synthetic Data
    - [ ] Tests fail pipeline on error
- [ ] JIRA-12.3: Agent Flow Tests (LangGraph)
    - [ ] Normal, callback & failure paths tested
- [ ] JIRA-12.4: Guardrails Validation in CI
    - [ ] Unsafe prompts blocked in CI
- [ ] JIRA-12.5: Build & Push Docker Image to ACR
    - [ ] Only after successful tests
- [ ] JIRA-12.6: Deploy to Azure (Non-Prod)
    - [ ] Auto-deploy to test env
    - [ ] Health check validated

## 🟦 EPIC 13 — Test Observability
- [ ] JIRA-13.1: Log Validation Tests
    - [ ] Logs generated
    - [ ] No PII present
- [ ] JIRA-13.2: Synthetic Load Testing
    - [ ] Concurrent agent runs
    - [ ] System stable under load
