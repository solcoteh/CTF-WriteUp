# YaraRules0x100

## Overview

This is a **Medium General Skills** challenge from **picoCTF 2025**, made by *Nandan Desai / syreal*.

The description asks you to analyze a suspicious Windows executable and write YARA rules that detect it while avoiding false positives and false negatives.

## Goal

Create YARA rules that match all test cases (positive and negative samples) and submit them to the remote checker.

## Tools Used

| Tool | What it does |
| --- | --- |
| `unzip` | Extracts `suspicious.exe` from the password-protected archive (`picoctf`). |
| `strings` | Shows readable strings in packed and unpacked binaries. |
| YARA rule syntax | Writes detection rules. |
| `nc` / Python socket | Sends the rule file to the challenge checker. |

## Important Concepts

- **YARA:** a pattern-matching tool used to identify malware by strings, bytes, and conditions.
- **Packed executable:** `suspicious.exe` is UPX-compressed, so important strings are hidden until unpacked.
- **False positive:** rule matches a benign file.
- **False negative:** rule misses a malicious file it should detect.

## Step-by-Step Explanation

![The YaraRules0x100 challenge page](images/challenge-overview.png)

### 1. Download and inspect the sample

The challenge provides `suspicious.zip` with password `picoctf`.

```bash
unzip -P picoctf suspicious.zip -d suspicious_out
file suspicious_out/suspicious.exe
```

Output:

```text
PE32 executable for MS Windows 6.00 (GUI), Intel i386, UPX compressed
```

### 2. Look for unique strings

Strings in the packed sample include:

```text
UPX!
YaraRules0x100
NtQuery
```

Unpacking with UPX (or checking the unpacked sample referenced in the source write-up) reveals unique strings such as:

```text
Welcome to the YaraRules0x100 challenge!
LoadLibrary
VirtualProtect
```

### 3. Write YARA rules

A working rule set has two parts: one for the packed sample and one for the unpacked sample.

```yara
rule packed_YaraRules0x100 {
    strings:
        $upx1 = "UPX!" ascii
        $upx2 = "UPX0" ascii
        $upx3 = "UPX1" ascii
        $str1 = "YaraRules0x100" ascii
        $str2 = "LoadLibrary" ascii
        $str3 = "VirtualProtect" ascii
    condition:
        uint16(0) == 0x5A4D and any of ($upx*) and all of ($str*)
}

rule unpacked_YaraRules0x100 {
    strings:
        $str1 = "Welcome to the YaraRules0x100 challenge!" ascii
        $str2 = "Suspicious" wide ascii
        $str3 = "picoCTF" wide ascii
        $str4 = "This is a fake malware. It means no harm" wide ascii
        $in1 = "SHELL32.dll" ascii
        $in2 = "KERNEL32.dll" ascii
        $api1 = "OpenProcess" ascii
        $api2 = "CreateToolhelp32Snapshot" ascii
        $api3 = "GetProcAddress" ascii
        $api4 = "GetCurrentProcess" ascii
        $api5 = "GetCurrentProcessId" ascii
        $api6 = "CreateThread" ascii
        $api7 = "IsDebuggerPresent" ascii
        $api8 = "QueryPerformanceCounter" ascii
        $api9 = "LookupPrivilegeValue" ascii
        $api10 = "AdjustTokenPrivileges" ascii
        $api11 = "DebugActiveProcess" ascii
        $api12 = "Sleep" ascii
        $sec1 = "<requestedExecutionLevel level='asInvoker' uiAccess='false' />" ascii
    condition:
        any of ($str*) and any of ($in*) and all of ($api*) and all of ($sec*)
}
```

The rule is also saved at [attachments/sample.yar](attachments/sample.yar).

### 4. Submit the rule

The challenge page shows a command like:

```bash
socat -t60 - TCP:xebec.cylabacademy.net:14009 < sample.yar
```

If `socat` is not available, use Python:

```python
import socket

data = open('sample.yar', 'rb').read()
s = socket.create_connection(('xebec.cylabacademy.net', 14009), 10)
s.sendall(data)
s.shutdown(socket.SHUT_WR)
print(s.recv(65535).decode(errors='ignore'))
s.close()
```

The checker responds:

```text
Status: Passed
Congrats! Here is your flag: academy{yara_rul35_r0ckzzz_3fd2bd06}
```

## Result

```text
academy{yara_rul35_r0ckzzz_3fd2bd06}
```

## What We Learned

- UPX-packed samples hide useful strings; unpack them before writing signatures.
- Good YARA rules use multiple unique indicators and PE headers to avoid false positives.
- `uint16(0) == 0x5A4D` is the classic "MZ" check for Windows PE files.
- Test rules against both positive and negative samples.
