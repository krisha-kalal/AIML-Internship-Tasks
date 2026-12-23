from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_cohere import CohereRerank
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv()

chunks = [
"HR-001: Full-time employees receive 22 days of paid annual leave per calendar year, accrued monthly at 1.83 days.",
    "HR-002: Unused annual leave up to a maximum of 5 days may be carried over into Q1 of the following calendar year, expiring March 31.",
    "HR-003: Sick leave is capped at 12 paid days per year; absences exceeding 3 consecutive days require a registered doctor's note.",
    "HR-004: Primary caregivers are eligible for 16 weeks of fully paid parental leave after completing 6 months of continuous employment.",
    "HR-005: Secondary caregivers receive 4 weeks of paid parental leave, which must be taken within 6 months of the child's birth or adoption.",
    "HR-006: Bereavement leave grants up to 5 paid days for immediate family members and 2 paid days for extended family members.",
    "HR-007: Jury duty and military reserve service are granted as paid administrative leave upon submission of official court or military summons.",
    "HR-008: Sabbatical leave of 4 weeks paid is unlocked after 5 consecutive years of full-time service, subject to manager approval 90 days prior.",
    "HR-009: Employees resigning voluntarily must provide a 30-day notice period; senior managers and directors must provide 60 days notice.",
    "HR-010: Exit interviews are conducted by HR 48 hours prior to the final working day, at which time all company hardware must be returned.",

    "FIN-011: Remote employees receive a one-time $600 home office setup stipend upon onboarding for ergonomic chairs, desks, or monitors.",
    "FIN-012: Monthly internet and mobile data reimbursement is capped at $65 per month and requires an itemized telecom invoice.",
    "FIN-013: Domestic business travel meal expenses are reimbursed up to $75 per day; alcohol is strictly excluded from meal claims.",
    "FIN-014: International business travel per diem for meals and incidentals is $120 per day, adjusted according to destination tier.",
    "FIN-015: Flights under 5 hours must be booked in Economy class; flights exceeding 5 hours are eligible for Premium Economy.",
    "FIN-016: Expense reports must be submitted in Expensify within 15 business days of the transaction date; late claims require VP approval.",
    "FIN-017: Client entertainment expenses exceeding $250 require pre-approval from the Regional Sales Director via Slack or email.",
    "FIN-018: Co-working space day passes are reimbursable up to $40 per day when traveling to cities without a corporate office.",

    "SEC-019: All corporate laptops must have full-disk encryption (FileVault or BitLocker) enabled and verified via MDM before network access.",
    "SEC-020: Multi-Factor Authentication (MFA) using hardware security keys (YubiKey) or authenticator apps is mandatory for Okta SSO; SMS OTP is prohibited.",
    "SEC-021: Production database access requires a temporary Just-In-Time (JIT) privilege elevation ticket approved by the on-call SRE lead.",
    "SEC-022: Corporate VPN (WireGuard) must be active whenever accessing internal staging dashboards, Jira, or Confluence from public Wi-Fi.",
    "SEC-023: Split-tunneling on the corporate VPN is disabled by default to prevent DNS leaks and ensure all traffic routes through the cloud firewall.",
    "SEC-024: API keys, database credentials, and private certificates must never be committed to Git repositories; use HashiCorp Vault for secret injection.",
    "SEC-025: Compromised credentials or suspected phishing emails must be reported within 15 minutes using the 'Report Phish' button or #sec-incident.",
    "SEC-026: USB mass storage devices are blocked on all company-managed endpoints via CrowdStrike Falcon device control policies.",
    "SEC-027: Password rotation is enforced every 180 days for service accounts, while SSO passwords must be at least 16 characters long.",
    "SEC-028: Third-party SaaS tools require a formal Vendor Security Review before connecting via OAuth to Google Workspace or Slack.",

    "ENG-029: All pull requests targeting the main branch require at least two peer code reviews and passing unit test coverage above 85%.",
    "ENG-030: Production deployments follow a blue-green canary rollout strategy, starting at 5% traffic for 30 minutes before full promotion.",
    "ENG-031: Database schema migrations must be backward-compatible so zero-downtime rollbacks remain possible for 48 hours post-deploy.",
    "ENG-032: Public REST APIs enforce rate limiting at 1,000 requests per minute per API key, returning HTTP 429 with a Retry-After header.",
    "ENG-033: Internal microservice communication uses gRPC with mTLS certificates automatically rotated every 24 hours by Istio service mesh.",
    "ENG-034: P1 critical production incidents require an engineer acknowledgment within 5 minutes and a Root Cause Analysis (RCA) document within 48 hours.",
    "ENG-035: Feature flags in LaunchDarkly must be cleaned up and removed from the codebase within 30 days of reaching 100% general availability.",
    "ENG-036: Python services must pin exact dependency versions in requirements.txt and pass Bandit static security scans in CI/CD.",
    "ENG-037: Container images must be built on distroless or Alpine base images and scanned with Trivy for critical CVEs before pushing to ECR.",
    "ENG-038: Staging environments automatically scale down to zero pods every night at 10:00 PM UTC to reduce AWS cloud infrastructure spend.",

    "PRD-039: The Starter SaaS tier costs $29/month per seat and includes 50 GB of cloud storage, standard email support, and 30-day log retention.",
    "PRD-040: The Pro SaaS tier costs $79/month per seat and includes 500 GB of storage, SSO integration, API webhooks, and 1-year log retention.",
    "PRD-041: Enterprise plans offer custom annual pricing, dedicated single-tenant VPC hosting, custom data residency, and a 99.99% uptime SLA.",
    "PRD-042: Standard SLA guarantees 99.9% monthly uptime for Pro customers; downtime below 99.9% entitles customers to a 15% service credit.",
    "PRD-043: API deprecation notices are published at least 6 months prior to sunsetting any v1 or v2 endpoint.",
    "PRD-044: Free trial accounts remain active for 14 days without requiring a credit card, after which they downgrade to read-only mode for 7 days.",
    "PRD-045: Customer data exports are supported in JSON, Parquet, and CSV formats via the asynchronous bulk-export API endpoint.",
    "PRD-046: Custom webhook retries use exponential backoff across 6 attempts over 24 hours before marking the endpoint as failing.",
    "PRD-047: Mobile app offline sync stores up to 500 MB of encrypted SQLite records locally and reconciles conflicts using last-write-wins timestamps.",

    "LEG-048: GDPR Right-to-Erasure (RTBF) deletion requests must be verified and purged from primary and backup storage within 30 calendar days.",
    "LEG-049: Customer data for EU Enterprise clients is hosted exclusively in AWS eu-central-1 (Frankfurt) to satisfy Schrems II residency rules.",
    "LEG-050: HIPAA Business Associate Agreements (BAAs) are available exclusively on Enterprise plans with encrypted-at-rest KMS customer keys.",
    "LEG-051: All customer support tickets are triaged by severity: P1 (System Down) has a 15-minute first-response target; P4 (General Inquiry) has 24 hours.",
    "LEG-052: Support agents must never ask customers for passwords, full credit card numbers, or unmasked API secrets inside Zendesk tickets.",
    "LEG-053: Annual SOC 2 Type II audit reports and penetration test summaries are shared with prospects only after signing a mutual NDA.",
    "LEG-054: Intellectual property created by employees using company equipment or during working hours belongs exclusively to the company.",
    "LEG-055: Open-source contributions to external repositories require prior approval from the Open Source Program Office (OSPO) to verify license compatibility.",
    "LEG-056: Vendor contracts exceeding $25,000 annually require dual sign-off from Legal Counsel and the Chief Financial Officer."
]

docs = [Document(page_content=chunk, metadata={"source":f"chunk_{i}"}) for i,chunk in enumerate(chunks)]

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=docs, embedding=embedding_model, collection_metadata={"hnsw:space":"cosine"})
vector_retriever = vectorstore.as_retriever(search_kwargs={"k":20})

bm25_retriever = BM25Retriever.from_documents(docs)
bm25_retriever.k = 20

hybrid_retriever = EnsembleRetriever(retrievers=[vector_retriever,bm25_retriever], weights=[0.7,0.3])

reranker = CohereRerank(model="rerank-english-v3.0", top_n=3, cohere_api_key=os.getenv("CO_API_KEY") or os.getenv("COHERE_API_KEY"))

test_questions = [
    {"query": "Can I use SMS codes for login or split tunneling on the VPN?", "expected": ["SEC-020", "SEC-023"]},
    {"query": "How long do I have to submit my meal receipts after a domestic trip?", "expected": ["FIN-013", "FIN-016"]},
    {"query": "What happens to my unused vacation days at the end of the year?", "expected": ["HR-002"]},
    {"query": "How fast do we respond to a critical outage versus a customer P1 ticket?", "expected": ["ENG-034", "LEG-051"]},
    {"query": "What is the monthly stipend for home internet and one-time office setup?", "expected": ["FIN-011", "FIN-012"]},
    {"query": "How many weeks of paid leave do primary and secondary caregivers get?", "expected": ["HR-004", "HR-005"]},
    {"query": "What are the requirements for merging a pull request into main?", "expected": ["ENG-029"]},
    {"query": "Where is EU Enterprise customer data hosted and how long do GDPR deletions take?", "expected": ["LEG-048", "LEG-049"]},
    {"query": "What is the price, storage, and uptime SLA for the Pro SaaS plan?", "expected": ["PRD-040", "PRD-042"]},
    {"query": "How quickly must phishing emails be reported and where should API secrets be stored?", "expected": ["SEC-024", "SEC-025"]}
]

plain_score = 0
rerank_score = 0

for item in test_questions:
    query = item["query"]
    expected = item["expected"]

    all_docs = hybrid_retriever.invoke(query)

    plain_docs = all_docs[:3]
    plain_ids = []
    for doc in plain_docs:
        plain_ids.append(doc.page_content.split(":")[0])

    twenty_docs = all_docs[:20]
    three_docs = reranker.compress_documents(twenty_docs, query)
    rerank_ids = []
    for doc in three_docs:
        rerank_ids.append(doc.page_content.split(":")[0])

    plain_found_all = True
    for j in expected:
        if j not in plain_ids:
            plain_found_all = False

    rerank_found_all = True
    for k in expected:
        if k not in rerank_ids:
            rerank_found_all = False

    if plain_found_all:
        plain_score += 1
    if rerank_found_all:
        rerank_score += 1

    print("\nQuestion:", query)
    print("Expected: ", expected)
    print("Plain Top-3 :", plain_ids, ", Passed:", plain_found_all)
    print("Rerank Top-3:", rerank_ids, ", Passed:", rerank_found_all)

print("\nFinal Score:")
print("Plain Top-3:", plain_score, "out of", len(test_questions))
print("Rerank Top-3:", rerank_score, "out of", len(test_questions))