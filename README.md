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
index.html              the course plan, the lesson list and the checklist
assets/style.css        one stylesheet
lessons/01-access.html  lesson 1, and the lessons that follow
```
