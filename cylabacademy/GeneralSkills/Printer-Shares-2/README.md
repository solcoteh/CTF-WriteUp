# Printer Shares 2

## Overview

This is a **Hard General Skills** challenge from **picoCTF 2026**, made by *Janice He*.

It is the second part of the Printer Shares series: "A Secure Printer is now in use. I'm confident no one can leak the message again... or can you?"

## Goal

Find a flaw in a "secure" print setup and read the leaked message.

## Tools Used

| Tool | What it does |
| --- | --- |
| `nc`, `curl` | Talk to the print server. |
| `lpstat`, `lpq` | Standard print-queue tools (on the webshell). |

## Important Concepts

- **Security by configuration:** printers are often left open or use old protocols.
- **Spooling:** files waiting to be printed stay on the server.
- **Printer Shares series:** each part is harder and builds on the previous one.

## Step-by-Step Explanation

![The Printer Shares 2 challenge page](images/challenge-overview.png)

The instance was not launched for this write-up, so there is no captured traffic to show.

The expected path, based on the series and the page, is:

1. Launch the instance and open the print server address.
2. Enumerate the printer and its queues.
3. Find where the "secure" printer keeps or exposes the message.
4. Read the flag.

## Status

**Not solved.** No flag was recovered. The instance was not launched because the earlier print-server probes in this series could not even get a reply, and this part is marked Hard.

## What We Learned

- "Secure" is a claim, not a proof. Print servers have a long history of leaks.
- Enumeration comes before exploitation: list queues, jobs and shares.

## Notes for the Next Attempt

- Launch the instance and use the webshell.
- Look for open queues, job listings, and leftover spool files.
