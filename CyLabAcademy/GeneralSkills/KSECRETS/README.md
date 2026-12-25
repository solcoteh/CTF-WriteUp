# KSECRETS

## Overview

This is a **General Skills** challenge from **picoCTF 2026**, made by *Darkraicg492*.

A small Kubernetes cluster is running for you. The description says the flag is in the cluster's **secrets**. You get a kubeconfig file (the configuration used by `kubectl`), and the cluster API address.

## Goal

Learn what a Kubernetes secret is and how to read one.

## Tools Used

| Tool | What it does |
| --- | --- |
| `kubectl` (or a HTTPS client) | Talks to the Kubernetes API. |
| `python` + `ssl` | Alternative: uses the kubeconfig certificates with a plain HTTPS request. |

## Important Concepts

- **Kubernetes:** a system that runs and manages containers.
- **Secret:** a Kubernetes object that stores small pieces of private data (passwords, tokens, keys). The data is Base64-encoded, not encrypted by default.
- **kubeconfig:** a YAML file with the API server address, a certificate authority, and a client certificate/key.
- **API server:** the HTTPS endpoint that `kubectl` talks to.
- **Namespace:** a group of objects. The flag was in the `academy` namespace.

## Step-by-Step Explanation

![The KSECRETS challenge page](images/challenge-overview.png)

### Step 1: Launch the instance

Wait about a minute. The page then shows:

```text
Kubernetes is running at: chatelaine.cylabacademy.net : 16074
You can find your configuration file here.
```

### Step 2: Download the kubeconfig

Click the link. The file looks like this (values shortened):

```yaml
clusters:
- cluster:
    certificate-authority-data: LS0t...
    server: https://127.0.0.1:6443
users:
- name: default
  user:
    client-certificate-data: LS0t...
    client-key-data: LS0t...
```

The server address inside the file is a local address. Use the public address and port from the challenge page.

### Step 3: Option A - use kubectl

```bash
export KUBECONFIG=./kubeconfig.yaml
kubectl config set-cluster default --server=https://chatelaine.cylabacademy.net:16074
kubectl get secrets -n academy
kubectl get secret ctf-secret -n academy -o jsonpath='{.data.flag}' | base64 -d
```

### Step 4: Option B - use Python

```python
import base64, json, re, ssl, urllib.request
config = open("kubeconfig.yaml").read()
def field(name):
    return base64.b64decode(re.search(name + r":\\s*(\\S+)", config).group(1))
open("ca.crt","wb").write(field("certificate-authority-data"))
open("client.crt","wb").write(field("client-certificate-data"))
open("client.key","wb").write(field("client-key-data"))
ctx = ssl.create_default_context(cafile="ca.crt")
ctx.check_hostname = False   # the k3s cert is issued for 127.0.0.1
ctx.load_cert_chain("client.crt", "client.key")
url = "https://chatelaine.cylabacademy.net:16074/api/v1/secrets"
data = json.loads(urllib.request.urlopen(urllib.request.Request(url), context=ctx).read())
for item in data["items"]:
    for key, value in (item.get("data") or {}).items():
        print(item["metadata"]["namespace"], item["metadata"]["name"], key,
              base64.b64decode(value).decode())
```

### Step 5: Read the result

```text
academy ctf-secret flag academy{ks3cr375_41n7_s4f3_0185ce57}
```

## Result

```text
academy{ks3cr375_41n7_s4f3_0185ce57}
```

## What We Learned

- A Kubernetes secret is Base64 data, not strong encryption.
- The kubeconfig holds the address and the client identity.
- Anyone with the client certificate can use the API directly, without `kubectl`.
- Check namespaces: the interesting object was in `academy`, not `default`.
