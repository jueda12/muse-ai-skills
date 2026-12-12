To install the PHP Shared Session Failover Demo skill, save the source below as ~/workspace/skills/php-shared-session-failover-demo/SKILL.md, then tell Muse to use it whenever you need evidence that a PHP session survives a load-balancer failover.

--- SOURCE ---
---
name: php-shared-session-failover-demo
metadata:
  display-name: PHP Shared Session Failover Demo
  use-when: you need evidence that a PHP session survives a load-balancer failover
  short-description: Prove shared PHP sessions survive a node failover, safely
description: Plan, run and evidence a demo that PHP server-side sessions survive a load-balancer failover, using an isolated staging environment, a temporary access-controlled probe page and redacted evidence. Trigger phrases: "demo shared php sessions", "prove session failover", "test session persistence across nodes", "示范 PHP session 故障切换".
---

## Purpose

An application spread over several web nodes keeps a user logged in across a failover only if session state does not live on one machine. This skill produces evidence for or against that, without touching production and without publishing a page that leaks session internals. The demonstration is only worth anything if the failover is real and the observation is from the same client session on both sides.

## Workflow

1. Confirm the environment is staging or a lab, reachable only from a private network or behind authentication. If the user points at production, decline and offer the staging version.
2. Establish the baseline: which session handler each node uses, where session state actually lives, whether all nodes point at the same store, and what permissions the service identity has there. Read the current configuration before proposing any change, and record a rollback path.
3. Create one temporary probe page, deployed to every participating node, that starts a session, issues a random demo id on first visit, increments a counter on later visits, and prints only: node alias, demo id, counter, session storage type. It must not print session identifiers, raw session data, real hostnames, filesystem paths or connection details.
4. Syntax-check the probe with the PHP runtime each node actually loads. Treat that as a syntax check only, not proof of read and write access to the shared store.
5. Open one browser session through the load balancer and record the redacted node alias, demo id and counter across several refreshes.
6. Perform the failover using an approved staging method: drain or mark the current backend unavailable at the balancer. Never stop, restart or kill a production node, and never pull a node the user has not cleared for testing.
7. Wait for health checks to settle, then refresh in the same browser session. The node alias must change while the demo id persists and the counter keeps increasing.
8. If the result is wrong, restore the backend first, then investigate in this order: session handler mismatch, store path or credentials divergence, service identity permissions, health-check configuration, sticky-session behaviour masking the fault.
9. Tear down and report.

## Output Contract

- A short plan before any change: nodes, store, probe location, approved failover method, rollback step, and the exact evidence that would count as pass or fail.
- A result table: timestamp, node alias, demo id, counter, observed switch duration.
- A verdict of pass, fail or inconclusive, with the specific observation that decided it.
- A list of configuration differences found between nodes, if any.
- A cleanup record confirming the probe page, its route and any test session data are gone and the endpoint no longer responds.
- Anything not executed is labelled not executed.

## Operating Rules

- Staging or isolated lab only. Production failover tests require a separate explicit approval and are still out of scope here.
- No credentials, connection strings, storage keys or real infrastructure identifiers in the page, the evidence, the commit or the chat summary.
- Keep the probe behind authentication or private network access, and delete it when the demo ends. It is a diagnostic, not a feature.
- Do not disable security controls to make the demo pass, and do not extend session lifetime beyond what the test needs.
- Do not report success on node switching alone: persistence of the same session across that switch is the actual claim.
- Restore the environment before drawing conclusions, so a failed test does not leave the lab broken.
