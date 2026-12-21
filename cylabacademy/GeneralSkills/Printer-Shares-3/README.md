# Printer Shares 3

## Overview

This is a **Hard General Skills** challenge from **picoCTF 2026**, made by *Janice He*.

The description says: "I accidentally left the debug script in place... Well, I think that's fine - No one could possibly access my super secure directory."

This is a hint about an exposed debug script and a directory that is not as safe as it looks.

## Goal

Find and use the leftover debug script to read the flag.

## Tools Used

| Tool | What it does |
| --- | --- |
| A browser | Launches the instance. |
| `nc`, `curl` | Talk to the service. |

## Important Concepts

- **Debug code in production:** debug endpoints often leak files or run commands.
- **Directory traversal:** using `../` or absolute paths to leave an intended folder.
- **Least privilege:** a service should only see the files it needs.

## Step-by-Step Explanation

![The Printer Shares 3 challenge page](images/challenge-overview.png)

The instance was not launched for this write-up, so there is no captured traffic to show.

The expected path is:

1. Launch the instance.
2. Find the debug script (the page or the service will point to it).
3. Read the script and look for a file path, a command, or an access check.
4. Use it to reach the "super secure directory".
5. Read the flag.

## Status

**Not solved.** No flag was recovered. The instance was not launched, because the print-server service in this series did not respond to safe probes in this environment.

## What We Learned

- Debug code is a common real-world vulnerability.
- "Nobody can access it" is not a security control. Access checks are.

## Notes for the Next Attempt

- Launch the instance.
- Look for hidden routes, file parameters, and any leftover `.py` or `.sh` file served by the print server.
