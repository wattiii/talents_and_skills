---
name: aws_feature_coach
description: >
  Skill guide for new AWS Solution Architects to learn core AWS features,
  services, and architecture patterns, with the Well‑Architected Framework
  integrated at the start and end of the onboarding flow.
category: software-development
tags:
  - aws
  - solution-architect
  - cloud
  - well-architected
---

# AWS Feature Coach – Onboarding Skill

## Well‑Architected Framework Overview
The AWS Well‑Architected Framework provides best‑practice guidance across six
pillars: **Operational Excellence, Security, Reliability, Performance Efficiency,
Cost Optimization, and Sustainability**. Every solution architect should internalize
these pillars because they inform design decisions, trade‑offs, and long‑term
maintainability. Throughout this skill you’ll see callout boxes linking each
topic to the relevant pillar(s).

> **Why it matters:** Aligning your architectures with the Framework from day one
> reduces rework, improves security posture, and helps control cost over the
> lifecycle of any solution.

## Purpose
Accelerate a new AWS Solution Architect's productivity by walking through the
official **AWS Agent Toolkit setup** and then reinforcing the key services,
best practices, and architectural patterns they will use on the job, always
through the lens of the Well‑Architected Framework.

## Prerequisites (before starting the skill)
- A macOS, Linux, or Windows workstation with a modern shell.
- `curl` (macOS/Linux) or PowerShell (Windows) available.
- `uv` package manager installed (install per the setup docs if missing).
- Internet access to `https://awscli.amazonaws.com`.

## Step‑by‑step Onboarding (follow the AWS Agent Toolkit setup)

| Step | Action | Key Command | What you learn (Well‑Architected link) |
|------|--------|-------------|----------------------------------------|
| **1** | Detect OS | `uname -s` (Unix) or `$env:OS` (PowerShell) | Identify installer branch – foundational for a stable environment (Operational Excellence). |
| **2** | Install AWS CLI v2 | `curl -fsSL https://awscli.amazonaws.com/v2/install.sh \| bash` (macOS/Linux) <br> `irm https://awscli.amazonaws.com/v2/install.ps1 \| iex` (Windows) | CLI is the primary tool for all later AWS interactions. |
| **3** | Set default Region | `aws configure set region <region> --profile <profile_name>` | Region selection affects service endpoints and costs (Cost Optimization). |
| **4** | Authenticate | `aws login --region <region> --profile <profile_name>` | Browser‑based sign‑in; credentials valid 12 h, renewable 90 d. |
| **5** | Verify identity | `aws sts get-caller-identity --profile <profile_name>` | Confirm correct account/ARN; builds confidence in permissions (Security). |
| **6** | Install Agent Toolkit | `aws configure agent-toolkit --yes --region us-east-1 --profile <profile_name>` | Introduces the MCP server and skill catalog; `us-east-1` is required regardless of your default region. |
| **7** | Add profile to MCP config | Edit each AI tool's `aws-mcp` entry, inserting: <br>`"env": {"AWS_MCP_PROXY_PROFILES": "<profile_name>"}` | Cross‑account switching via `AWS_MCP_PROXY_PROFILES`. |
| **8** | List available skills | `aws agent-toolkit list-available-skills --region us-east-1 --profile <profile_name>` | See the growing catalog of ready‑made agent skills. |
| **9** | Append AWS experience rules | - New experience: `aws-starter-rules.md` <br> - Advanced experience: `aws-agent-rules.md` <br> Append (or create) under `CLAUDE.md`, `AGENTS.md`, `.cursor/rules/*.mdc`, or `.kiro/steering/*.md` with `<!-- BEGIN AWS Agent Toolkit rules -->…<!-- END AWS Agent Toolkit rules -->` | Rules file teaches the AI tool AWS‑specific prompts and patterns. |
| **10** | Final verification | Close and reopen the terminal; try a sample prompt such as “Please make a single‑page webapp game and deploy it to AWS.” | Confirms the full pipeline is live. |

> **Setup is complete!** Close this session and start a new one. Your AI tool will automatically use the rules and skill files we just installed.

## Core AWS Services a Solution Architect Should Know
(After onboarding, dive into these service categories, each mapped to Well‑Architected pillars)

| Category | Representative Services | Typical Architectural Role | Well‑Architected Pillar(s) |
|----------|------------------------|---------------------------|----------------------------|
| **Compute** | EC2, ECS, Fargate, Lambda | Choosing between virtual machines, containers, or serverless. | Operational Excellence, Cost Optimization |
| **Storage** | S3, EBS, Glacier, FSx | Durable object storage, block storage, archiving, Windows‑native file. | Reliability, Cost Optimization |
| **Database** | RDS (PostgreSQL, MySQL, SQL Server), DynamoDB, Aurora, Neptune | Relational vs. NoSQL vs. graph; multi‑AZ design. | Reliability, Security, Cost Optimization |
| **Networking** | VPC, Transit Gateway, Route 53, CloudFront | Isolated networks, global routing, DNS, edge caching. | Operational Excellence, Performance Efficiency |
| **Security & IAM** | IAM, KMS, Secrets Manager, WAF, GuardDuty | Principle of least privilege, encryption at rest/in‑transit, threat detection. | Security, Operational Excellence |
| **Observability** | CloudWatch, X‑Ray, CloudTrail, Config | Metrics, logs, tracing, compliance auditing. | Operational Excellence, Reliability |
| **Integration** | SQS, SNS, EventBridge, Step Functions | Decoupling, event‑driven workflows, orchestration. | Operational Excellence, Reliability |
| **AI/ML** | SageMaker, Bedrock, Rekognition, Polly | Adding predictive AI or LLM‑powered features. | Performance Efficiency, Cost Optimization |
| **Management & Governance** | AWS Organizations, Control Tower, AWS Health, Budgets | Multi‑account strategy, policy as code, cost monitoring. | Security, Operational Excellence, Cost Optimization |

## Hands‑On Exercises (pick one after the onboarding)
Each exercise includes a brief Well‑Architected checkpoint.

1. **Deploy a static website** – Create an S3 bucket, enable static website hosting, upload an `index.html`, and make it public via a Route 53 alias.  
   *Checkpoint:* Use S3 bucket policies least‑privilege (Security) and enable S3 Glacier for old versions (Cost Optimization).

2. **Containerize a Flask app** – Write a Dockerfile, push to ECR, deploy to Fargate with a simple task definition.  
   *Checkpoint:* Set resource limits on the task definition (Performance Efficiency) and enable CloudWatch logs (Operational Excellence).

3. **Serverless API** – Use Lambda + API Gateway; add DynamoDB table; protect with Cognito user pool.  
   *Checkpoint:* Apply least‑privilege IAM roles (Security) and configure DynamoDB on‑demand pricing (Cost Optimization).

4. **VPC Peering** – Set up two VPCs in different accounts, establish a peering connection, and allow cross‑account subnet routing.  
   *Checkpoint:* Use Security Groups and Network ACLs to restrict traffic (Security).

5. **Cost‑aware dashboard** – Pull CUR (Cost and Usage Report) into Athena, visualize daily spend with QuickSight.  
   *Checkpoint:* Tag resources consistently for cost allocation (Cost Optimization).

## Well‑Architected Framework Checklist (concluding)
Before moving to production, run through this quick checklist inspired by the six pillars:

- [ ] **Operational Excellence:** Automated deployment (CI/CD), runbooks for common incidents, regular review of operational metrics.
- [ ] **Security:** IAM least‑privilege, encryption at rest/in‑transit, enabled GuardDuty/WAF, secret management via Secrets Manager.
- [ ] **Reliability:** Multi‑AZ deployments, automated failover, health checks and alarms.
- [ ] **Performance Efficiency:** Right‑sized instances, use of managed services where appropriate, monitor latency and throughput.
- [ ] **Cost Optimization:** Tagging strategy, unused resource cleanup, Reserved Instances or Savings Plans for stable workloads.
- [ ] **Sustainability:** Prefer renewable‑energy‑matched Regions, optimize data transfer, recycle old snapshots.

> **If any item is “No,”** revisit the corresponding section in this skill, the Well‑Architected Framework whitepaper, or the AWS Well‑Architected Tool to add missing safeguards before promoting the workload to production.

## Continuing the Learning Path
- **AWS Certified Solutions Architect – Associate** official study guide (covers the Framework deeply).
- **Well‑Architected Framework** – Full whitepaper: https://docs.aws.amazon.com/well-architected/latest/welcome-western.html
- **AWS Skill Builder** – Free training paths role‑based for Solutions Architects.
- **Explore the skill catalog** – Run `aws agent-toolkit list-available-skills` regularly to discover new agent skills that automate common architecture tasks.

## References
- AWS Agent Toolkit setup instructions: https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/setup-instructions/setup.md
- AWS CLI documentation: https://docs.aws.amazon.com/cli/latest/userguide/
- Well‑Architected Framework: https://aws.amazon.com/well-architected/
- AWS Well‑Architected Tool: https://console.aws.amazon.com/wellarchitected/
- AWS Skill Builder: https://www.aws.training/skill-builder/

*End of skill.*