# Hi, I'm Eduardo Ferraz 👋

**Software engineer building LLM applications (RAG, model serving and coding agents) on a backend foundation in
Java, Node.js and Python.**
Full stack engineer at Gama Ensino · Computer Science student at the Federal University of Espírito Santo (UFES), Brazil.

## Impact so far

| | |
|---:|---|
| **Thousands** | of students use the education platform I work on at Gama Ensino |
| **7,900+** | commits in **73** company repositories since September 2024, 25 of them with 100+ (counted from git history) |
| **12** | Java/Spring Boot microservices I have contributed to, with 10+ commits each |
| **72%** | of the commits behind the essay-grading product: the AI service, the backend, the student app and the admin |
| **2** | native student apps: Android (Kotlin, Jetpack Compose), published on Google Play in November 2026, and iOS (Swift, SwiftUI) |
| **Hundreds** | of iFood delivery couriers covered by the engagement dashboards I built on Discola for the iFood partnership |
| **~60%** | less query code after replacing hand-written queries with dynamic JPA Specification filters |
| **0** | critical vulnerabilities left after penetration-test-driven security hardening |
| **12** | developers led as Technology Director at CT Junior, a junior enterprise at UFES, with **100%** of deliveries on time |

## Open source: public data people can actually use

Water, health, floods, food prices and what city hall decides: the data is public, but most people cannot read it. I pick
problems where fixing the data helps someone decide something. **Ten contributions accepted in December 2026, eleven under
review.** AI agents write them under my direction, and every submission says so.

**Accepted**

| The question someone has | What changed |
|---|---|
| **Is my tap water being tested?** | On [Geowatch](https://geowatch.cc), a Brazilian city now shows the day of its last *E. coli* test, how many samples failed, and how often a later test at the same place came back clean ([#64](https://github.com/Tokens4Humanity/geowatch/pull/64)) |
| **How much of our water is lost?** | 4,681 Brazilian cities can now look it up. In Vitória, 38 of every 100 liters ([#76](https://github.com/Tokens4Humanity/geowatch/pull/76)) |
| **What were we told before the flood?** | Civil-defense alerts leave the public feed about 12 hours after they are sent. An archive now keeps them, so a community can look back at what it was warned about, and when ([#67](https://github.com/Tokens4Humanity/geowatch/pull/67)) |
| **When food gets cheaper at the wholesale market, do I pay less?** | For tomatoes, mostly yes: a 10% drop there comes with a drop of about 7% in the shops within four months ([#5](https://github.com/Tokens4Humanity/pricecast/pull/5)) |
| **How many days a year do I work to pay taxes?** | The calendar on TAXDAQ now answers for Espírito Santo too, not only for São Paulo ([#11](https://github.com/Tokens4Humanity/taxdaq/pull/11)) |

**Under review: what each one fixes**

- **[DHIS2](https://dhis2.org/press/)**, the health information system used by health ministries in more than 75 countries: when a clinic downloads a patient list,
  a child's age can come out as the word "Improved" ([#26838](https://github.com/dhis2/dhis2-core/pull/26838)).
- **PySUS**, which researchers use to study Brazil's public health records: death records from 1979 to 1995 cannot be found by state
  ([#401](https://github.com/AlertaDengue/PySUS/pull/401)), and one state's data comes mixed with the whole country's ([#400](https://github.com/AlertaDengue/PySUS/pull/400)).
- **Querido Diário**, which opens official gazettes so residents can follow what city hall decides: 140 editions from Vitória are missing
  ([#1624](https://github.com/okfn-brasil/querido-diario/pull/1624)), and so is a gazette shared by dozens of towns ([#1625](https://github.com/okfn-brasil/querido-diario/pull/1625)).
- **Pyronear**, cameras that look for wildfire smoke: they cannot start watching when the alert server is down ([#517](https://github.com/pyronear/pyro-engine/pull/517)).
- **TAXDAQ**: can public records warn a community, months ahead, that its new school will be late? Often, yes ([#29](https://github.com/Tokens4Humanity/taxdaq/pull/29)).

## What I build

**LLM features in production.** At Gama Ensino, an education company, I build the platform's AI features:

- an essay-grading microservice that evaluates student essays against the ENEM rubric with the Gemini and ChatGPT APIs;
- question generation with a locally hosted Qwen model and RAG (Qdrant + BAAI/bge-m3 embeddings), with no per-call API cost.

**Serving open-weight models.** In a team project we built a gateway (Python, FastAPI, asyncio) in front of llama.cpp
inference nodes: per-node queues, load balancing, failover, token streaming over SSE, and output constrained by a JSON
Schema and validated again before it is released.

**Measuring before trusting the model.** Structured output, validation in code and a human fallback. In my n8n triage
demo all 8 answers were valid JSON, and a manual check still found 2 of them wrong; the README says so and names the next
step, a labeled evaluation set.

**Orchestrating coding agents.** I run Claude Code as a small team instead of a single assistant: one model plans the task
and writes the guide, another model executes it, and a reviewer agent checks the result before anything is published.

**Backend foundation.** Java/Spring Boot, Node.js/TypeScript and Python on PostgreSQL and AWS (Lambda, EventBridge): a
monolith-to-microservices migration, dynamic JPA Specification filters, and security hardening after penetration tests
(rate limiting, CSP, reCAPTCHA, JWT refresh tokens).

## Skills

- **LLM engineering:** LLM APIs (Gemini, OpenAI), open-weight models (Qwen on LM Studio and Ollama), RAG and embeddings
  (Qdrant, BAAI/bge-m3), structured output with JSON Schema, prompt engineering, n8n
- **AI-assisted development:** Claude Code with planner, executor and reviewer agents
- **Backend:** Java, Spring Boot, JPA, Node.js, TypeScript, Python, FastAPI, REST APIs
- **Mobile:** Kotlin with Jetpack Compose, Swift with SwiftUI
- **Data and cloud:** PostgreSQL, AWS (Lambda, EventBridge), Docker, Terraform, CI/CD
- **Quality and security:** JUnit, Mockito, Cypress, penetration-test-driven hardening, per-user access checks with tests

## Projects

| Project | What it is | Stack |
|---|---|---|
| [fhir-llm-gateway](https://github.com/Eduardo-Ferraz/fhir-llm-gateway) | **Implemented; real-model measurements pending.** Distributed gateway that serves open-weight LLMs on local infrastructure, with per-node queues, three balancing policies, failover, token streaming (SSE) and JSON-Schema-validated output, to turn clinical notes into structured records without sending health data to a cloud API. Team of three, Computer Networks course. The code is in private team repositories; this one holds the design record. | Python, FastAPI, asyncio, llama.cpp |
| [n8n-local-llm-support-triage](https://github.com/Eduardo-Ferraz/n8n-local-llm-support-triage) | Triage of food-delivery support messages with a local LLM: JSON-schema output, team and SLA from a routing table, human review when the answer does not validate. Includes a measured run and the 2 wrong answers a manual check found. | n8n, LM Studio, Qwen |
| [pagerank-search-engine](https://github.com/Eduardo-Ferraz/pagerank-search-engine) | The retrieval fundamentals behind RAG: an inverted index on a symbol table, PageRank with the power method and ranked queries. Team project. | C |
| [multithreaded-mini-kernel](https://github.com/Eduardo-Ferraz/multithreaded-mini-kernel) | Mini-kernel that schedules processes with pthreads: FCFS, Round Robin and preemptive priority, on one or two CPUs. Pair project. | C, pthreads |
| [happy-paws-go](https://github.com/Eduardo-Ferraz/happy-paws-go) | Clickable prototype of a dog-walking marketplace, generated with Lovable from Software Engineering requirements and refined by the team. **[Live demo](https://happypawss.lovable.app)** | React, Vite, TypeScript |

## Tech stack

<p>
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/java/java-original.svg" alt="Java" title="Java" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/spring/spring-original.svg" alt="Spring" title="Spring" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nodejs/nodejs-original.svg" alt="Node.js" title="Node.js" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" title="Python" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" alt="FastAPI" title="FastAPI" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg" alt="PostgreSQL" title="PostgreSQL" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/amazonwebservices/amazonwebservices-original.svg" alt="AWS" title="AWS" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" alt="Docker" title="Docker" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postman/postman-original.svg" alt="Postman" title="Postman" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" alt="Git" title="Git" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original-wordmark.svg" alt="GitHub" title="GitHub" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/typescript/typescript-original.svg" alt="TypeScript" title="TypeScript" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-plain.svg" alt="JavaScript" title="JavaScript" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg" alt="React" title="React" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nextjs/nextjs-original.svg" alt="Next.js" title="Next.js" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/angularjs/angularjs-original.svg" alt="Angular" title="Angular" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/ionic/ionic-original.svg" alt="Ionic" title="Ionic" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg" alt="HTML5" title="HTML5" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg" alt="CSS3" title="CSS3" />
  <img width="36" src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/cypressio/cypressio-original.svg" alt="Cypress" title="Cypress" />
</p>

## Contact

[LinkedIn](https://www.linkedin.com/in/eduardo-ferraz1)
