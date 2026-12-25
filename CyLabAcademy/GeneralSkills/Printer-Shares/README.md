# Printer Shares

## Overview

This is an easy **General Skills** challenge from **picoCTF 2026**, made by *Janice He*.

Someone sent an important file to a network printer. The challenge gives you a print-server address and asks you to get the file back.

## Goal

Talk to a real print service and retrieve a spooled file.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc` | Opens a TCP connection to the print server. |
| `python` | Sends custom requests (HTTP, IPP, PJL, LPD). |

## Important Concepts

- **Print protocols:** printers often speak IPP (Internet Printing Protocol), LPD, PJL or a raw port.
- **Service banner:** many services greet you first. This one did not.
- **Spool:** the queue of printed files kept by the print server.

## Step-by-Step Explanation

![The Printer Shares challenge page](images/challenge-overview.png)

### What was tried

1. Connected with `nc` and waited for a banner: nothing was sent.
2. Sent an HTTP request: `GET / HTTP/1.1` with a `Host` header: no reply.
3. Sent an IPP `Get-Printer-Attributes` request over HTTP: no reply.
4. Sent a PJL status command (`@PJL INFO STATUS`): no reply.
5. Sent an LPD status request: no reply.
6. Sent plain text: no reply.

Each connection was accepted, but the service never answered. That usually means the service expects a specific binary protocol, a complete job, or the platform webshell tools that the challenge page mentions.

## Status

**Not solved.** The flag was not recovered. The service accepted TCP connections but did not answer any of the safe probes above. A proper attempt needs the CyLab webshell with its printer tooling, which was not available in this environment.

## What We Learned

- A TCP service can accept a connection and still stay silent until it receives a valid request.
- Many printer protocols exist, and each has its own format.
- When a service does not reply, capture the exact bytes you sent. That is the evidence.

## Notes for the Next Attempt

- Use the platform webshell, which is listed as solvable for this challenge.
- Try the standard CUPS tools: `lpstat`, `lpq`, `ipptool`, `curl` to `/printers/`.
