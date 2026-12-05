# learn-aws

A nine-lesson AWS course, built on one real production system.

The lessons explain the AWS services that run a web application: identity, networks, containers,
the front door, data stores, deploys and observation. Each lesson has a diagram, the AWS rules,
the files to open in the source repository, and self-check questions.

**Read it here:** https://deepak-labs.github.io/learn-aws/

## How the pages are made

* Static HTML. No build step, no framework, no external file, no tracking.
* White background, black text.
* Diagrams are inline SVG, so every page works offline and prints correctly.
* The language is ASD-STE100 Simplified Technical English: short sentences, active voice,
  one meaning for each word.

## What the pages do not contain

The lessons name source files and describe the design. They contain no password, no key,
no account number, no bucket name and no internet address.

## Structure

```
index.html         the course plan, the lesson list and the checklist
assets/style.css   one stylesheet
lessons/           the nine lessons
check.py           the check that runs before a page is published
```

Run `python3 check.py` before you publish a change. It verifies the SVG, the tag balance,
the internal links, the forbidden words and the 25-word sentence limit.

## The lessons

1. **How AWS lets you in** — accounts, regions, zones, identity, policies, roles, OIDC
2. **Terraform: the written record of the system** — state, plan and apply, loops, switches, tests
3. **The network: your own building inside AWS** — address ranges, subnets, route tables, gateways, security groups
4. **Containers on ECS Fargate** — task definitions, services, the two roles, Spot capacity, automatic scaling
5. **The front door** — load balancer, health checks, CloudFront, certificates, DNS, the web firewall
6. **Where the data lives** — RDS, backups, S3, KMS keys, Secrets Manager
7. **How a new version goes live** — the image registry, migrations, zero downtime, rollback
8. **How you see what happens** — logs, metrics, alarms, events, Lambda
9. **Cost, safety and the final exercise** — the cost levers, defence in depth, one file through every layer
