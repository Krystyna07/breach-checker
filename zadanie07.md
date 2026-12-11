# ZADANIE1

FRONTEND-PRZED:

PS C:\Users\krysia\Documents\GitHub\breach-checker> docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ aquasec/trivy:0.76.0 image --severity HIGH,CRITICAL breach-checker-frontend:przed --ignore-unfixed 
2026-12-03T07:22:13Z    INFO    [vuln] Vulnerability scanning is enabled
2026-12-03T07:22:13Z    INFO    [secret] Secret scanning is enabled
2026-12-03T07:22:13Z    INFO    [secret] If your scanning is slow, please try '--scanners vuln' to disable secret scanning
2026-12-03T07:22:13Z    INFO    [secret] Please see https://trivy.dev/docs/v0.76/guide/scanner/secret#recommendation for faster secret detection
2026-12-03T07:22:13Z    INFO    Detected OS     family="alpine" version="3.24.3"
2026-12-03T07:22:13Z    INFO    [alpine] Detecting vulnerabilities...   os_version="3.24" repository="3.24" pkg_num=80
2026-12-03T07:22:13Z    INFO    Number of language-specific files       num=1
2026-12-03T07:22:13Z    INFO    [node-pkg] Detecting vulnerabilities...
2026-12-03T07:22:13Z    WARN    Using severities from other vendors for some vulnerabilities. Read https://trivy.dev/docs/v0.76/guide/scanner/vulnerability#severity-selection for details.

Report Summary

┌──────────────────────────────────────────────────────────────────────────────────┬──────────┬─────────────────┬─────────┐
│                                      Target                                      │   Type   │ Vulnerabilities │ Secrets │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ breach-checker-frontend:przed (alpine 3.24.3)                                    │  alpine  │       31        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/@types/sarif/package.json       │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/ansi-styles/package.json        │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/async/package.json              │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/balanced-match/package.json     │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/brace-expansion/package.json    │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/chalk/package.json              │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/color-convert/package.json      │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/color-name/package.json         │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/commander/package.json          │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/fs-extra/package.json           │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/glob/package.json               │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/graceful-fs/package.json        │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/has-flag/package.json           │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/is-extglob/package.json         │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/is-glob/package.json            │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/jsonfile/package.json           │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/lru-cache/package.json          │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/minimatch/package.json          │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/minipass/package.json           │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/node-sarif-builder/package.json │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/path-scurry/package.json        │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/strip-json-comments/package.js- │ node-pkg │        0        │    -    │
│ on                                                                               │          │                 │         │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/supports-color/package.json     │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/universalify/package.json       │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/node_modules/xml/package.json                │ node-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼──────────┼─────────────────┼─────────┤
│ usr/local/lib/node_modules/htmlhint/package.json                                 │ node-pkg │        0        │    -    │
└──────────────────────────────────────────────────────────────────────────────────┴──────────┴─────────────────┴─────────┘
Legend:
- '-': Not scanned
- '0': Clean (no security findings detected)


breach-checker-frontend:przed (alpine 3.24.3)
=============================================
Total: 31 (HIGH: 30, CRITICAL: 1)

┌───────────────┬─────────────────┬──────────┬────────┬───────────────────┬───────────────┬──────────────────────────────────────────────────────────────┐
│    Library    │  Vulnerability  │ Severity │ Status │ Installed Version │ Fixed Version │                            Title                             │
├───────────────┼─────────────────┼──────────┼────────┼───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ brotli-libs   │ CVE-2026-111497 │ CRITICAL │ fixed  │ 1.2.0-r1          │ 1.2.1-r0      │ brotli: Out-of-Bounds Write in Google Brotli Decoder         │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-111497                  │
├───────────────┼─────────────────┼──────────┤        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ busybox       │ CVE-2026-140044 │ HIGH     │        │ 1.37.0-r31        │ 1.37.0-r32    │ busybox: BusyBox: Information disclosure via unconfigured    │
│               │                 │          │        │                   │               │ HTTP daemon document root                                    │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-140044                  │
├───────────────┤                 │          │        │                   │               │                                                              │
│ busybox-binsh │                 │          │        │                   │               │                                                              │
│               │                 │          │        │                   │               │                                                              │
│               │                 │          │        │                   │               │                                                              │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ curl          │ CVE-2026-92392  │          │        │ 8.22.0-r0         │ 8.23.0-r0     │ curl: curl: HTTP/2 upload Use-After-Free                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-92392                   │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libcrypto3    │ CVE-2026-107494 │          │        │ 3.5.9-r0          │ 3.5.10-r0     │ openssl: OpenSSL: Denial of Service via unbounded QUIC frame │
│               │                 │          │        │                   │               │ queueing                                                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-107494                  │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-124709 │          │        │                   │ 3.5.9-r2      │ openssl: openssl: Denial of Service via memory leak in QUIC  │
│               │                 │          │        │                   │               │ stream handling...                                           │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-124709                  │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libcurl       │ CVE-2026-92392  │          │        │ 8.22.0-r0         │ 8.23.0-r0     │ curl: curl: HTTP/2 upload Use-After-Free                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-92392                   │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libexpat      │ CVE-2026-113351 │          │        │ 2.9.0-r0          │ 2.10.0-r0     │ expat: expat: Denial of Service via improper memory tracking │
│               │                 │          │        │                   │               │ in XML_ParserReset                                           │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-113351                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-115506 │          │        │                   │               │ expat: expat: Denial of Service via delayed entity           │
│               │                 │          │        │                   │               │ amplification detection                                      │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-115506                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-117610 │          │        │                   │               │ expat: expat: Denial of Service via NULL pointer dereference │
│               │                 │          │        │                   │               │ in external entity...                                        │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-117610                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-118370 │          │        │                   │               │ expat: expat: Denial of Service via integer overflow during  │
│               │                 │          │        │                   │               │ XML attribute parsing...                                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-118370                  │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libssl3       │ CVE-2026-107494 │          │        │ 3.5.9-r0          │ 3.5.10-r0     │ openssl: OpenSSL: Denial of Service via unbounded QUIC frame │
│               │                 │          │        │                   │               │ queueing                                                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-107494                  │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-124709 │          │        │                   │ 3.5.9-r2      │ openssl: openssl: Denial of Service via memory leak in QUIC  │
│               │                 │          │        │                   │               │ stream handling...                                           │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-124709                  │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libxml2       │ CVE-2026-11979  │          │        │ 2.13.9-r2         │ 2.13.9-r5     │ libxml2: libxml2: Arbitrary code execution in xmlcatalog     │
│               │                 │          │        │                   │               │ utility via buffer overflow                                  │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-11979                   │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86138  │          │        │                   │ 2.13.9-r4     │ libxml2: libxml2: Arbitrary code execution via heap-based    │
│               │                 │          │        │                   │               │ buffer overflow                                              │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86138                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86139  │          │        │                   │               │ libxml2: libxml2: Integer overflow in xmlURIEscapeStr may    │
│               │                 │          │        │                   │               │ lead to arbitrary code execution...                          │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86139                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86140  │          │        │                   │               │ libxml2: libxml2: Arbitrary code execution via stack-based   │
│               │                 │          │        │                   │               │ buffer overflow in xmlSnprintfElements                       │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86140                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86142  │          │        │                   │               │ libxml2: libxml2: Heap-based buffer overflow in xmlXPtrEval  │
│               │                 │          │        │                   │               │ due to xpointer length saturation...                         │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86142                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86143  │          │        │                   │               │ libxml2: libxml2: Data integrity issues due to integer       │
│               │                 │          │        │                   │               │ overflow in write callbacks...                               │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86143                   │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86144  │          │        │                   │ 2.13.9-r3     │ libxml2: libxml2: Information disclosure, SSRF, or denial of │
│               │                 │          │        │                   │               │ service due to improper...                                   │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86144                   │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libxslt       │ CVE-2026-125350 │          │        │ 1.1.43-r3         │ 1.1.43-r4     │ chromium-browser: Use after free in XML                      │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-125350                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-87636  │          │        │                   │               │ chromium-browser: chromium-browser: Type confusion in XML    │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-87636                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-9947   │          │        │                   │               │ chromium-browser: Use after free in XML                      │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-9947                    │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ nodejs        │ CVE-2026-123863 │          │        │ 24.22.1-r1        │ 24.22.3-r0    │ nodejs: Node.js: Denial of Service via improper HTTP/2       │
│               │                 │          │        │                   │               │ session teardown                                             │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123863                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-123864 │          │        │                   │               │ nodejs: nodejs: Information disclosure via HTTPS parser      │
│               │                 │          │        │                   │               │ re-entrancy                                                  │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123864                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-123865 │          │        │                   │               │ nodejs: Node.js: Denial of service via HTTP/2 session        │
│               │                 │          │        │                   │               │ resource leak during shutdown...                             │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123865                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-123866 │          │        │                   │               │ nodejs: Node.js: Information disclosure via use-after-free   │
│               │                 │          │        │                   │               │ during HTTP/2 stream teardown                                │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123866                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-123872 │          │        │                   │               │ nodejs: Node.js: Client certificate authentication bypass    │
│               │                 │          │        │                   │               │ via TLS renegotiation                                        │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123872                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-123874 │          │        │                   │               │ nodejs: nodejs: Denial of Service via HTTP/2 use-after-free  │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-123874                  │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-126051 │          │        │                   │               │ nodejs: nodejs: Denial of service via premature socket       │
│               │                 │          │        │                   │               │ closure during TLS handshake...                              │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-126051                  │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ ssl_client    │ CVE-2026-140044 │          │        │ 1.37.0-r31        │ 1.37.0-r32    │ busybox: BusyBox: Information disclosure via unconfigured    │
│               │                 │          │        │                   │               │ HTTP daemon document root                                    │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-140044                  │
└───────────────┴─────────────────┴──────────┴────────┴───────────────────┴───────────────┴──────────────────────────────────────────────────────────────┘
PS C:\Users\krysia\Documents\GitHub\breach-checker> 

FRONTEND- PROD:

Report Summary

┌──────────────────────────────────────────────┬────────┬─────────────────┬─────────┐
│                    Target                    │  Type  │ Vulnerabilities │ Secrets │
├──────────────────────────────────────────────┼────────┼─────────────────┼─────────┤
│ breach-checker-frontend:prod (alpine 3.24.4) │ alpine │       13        │    -    │
└──────────────────────────────────────────────┴────────┴─────────────────┴─────────┘
Legend:
- '-': Not scanned
- '0': Clean (no security findings detected)


breach-checker-frontend:prod (alpine 3.24.4)
============================================
Total: 13 (HIGH: 13, CRITICAL: 0)

┌───────────────┬─────────────────┬──────────┬────────┬───────────────────┬───────────────┬──────────────────────────────────────────────────────────────┐
│    Library    │  Vulnerability  │ Severity │ Status │ Installed Version │ Fixed Version │                            Title                             │
├───────────────┼─────────────────┼──────────┼────────┼───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ busybox       │ CVE-2026-140044 │ HIGH     │ fixed  │ 1.37.0-r31        │ 1.37.0-r32    │ busybox: BusyBox: Information disclosure via unconfigured    │
│               │                 │          │        │                   │               │ HTTP daemon document root                                    │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-140044                  │
├───────────────┤                 │          │        │                   │               │                                                              │
│ busybox-binsh │                 │          │        │                   │               │                                                              │
│               │                 │          │        │                   │               │                                                              │
│               │                 │          │        │                   │               │                                                              │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libcrypto3    │ CVE-2026-107494 │          │        │ 3.5.9-r1          │ 3.5.10-r0     │ openssl: OpenSSL: Denial of Service via unbounded QUIC frame │
│               │                 │          │        │                   │               │ queueing                                                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-107494                  │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-124709 │          │        │                   │ 3.5.9-r2      │ openssl: openssl: Denial of Service via memory leak in QUIC  │
│               │                 │          │        │                   │               │ stream handling...                                           │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-124709                  │
├───────────────┼─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│ libssl3       │ CVE-2026-107494 │          │        │                   │ 3.5.10-r0     │ openssl: OpenSSL: Denial of Service via unbounded QUIC frame │
│               │                 │          │        │                   │               │ queueing                                                     │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-107494                  │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-124709 │          │        │                   │ 3.5.9-r2      │ openssl: openssl: Denial of Service via memory leak in QUIC  │
│               │                 │          │        │                   │               │ stream handling...                                           │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-124709                  │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ libxml2       │ CVE-2026-11979  │          │        │ 2.13.9-r3         │ 2.13.9-r5     │ libxml2: libxml2: Arbitrary code execution in xmlcatalog     │
│               │                 │          │        │                   │               │ utility via buffer overflow                                  │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-11979                   │
│               ├─────────────────┤          │        │                   ├───────────────┼──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86138  │          │        │                   │ 2.13.9-r4     │ libxml2: libxml2: Arbitrary code execution via heap-based    │
│               │                 │          │        │                   │               │ buffer overflow                                              │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86138                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86139  │          │        │                   │               │ libxml2: libxml2: Integer overflow in xmlURIEscapeStr may    │
│               │                 │          │        │                   │               │ lead to arbitrary code execution...                          │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86139                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86140  │          │        │                   │               │ libxml2: libxml2: Arbitrary code execution via stack-based   │
│               │                 │          │        │                   │               │ buffer overflow in xmlSnprintfElements                       │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86140                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86142  │          │        │                   │               │ libxml2: libxml2: Heap-based buffer overflow in xmlXPtrEval  │
│               │                 │          │        │                   │               │ due to xpointer length saturation...                         │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86142                   │
│               ├─────────────────┤          │        │                   │               ├──────────────────────────────────────────────────────────────┤
│               │ CVE-2026-86143  │          │        │                   │               │ libxml2: libxml2: Data integrity issues due to integer       │
│               │                 │          │        │                   │               │ overflow in write callbacks...                               │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-86143                   │
├───────────────┼─────────────────┤          │        ├───────────────────┼───────────────┼──────────────────────────────────────────────────────────────┤
│ ssl_client    │ CVE-2026-140044 │          │        │ 1.37.0-r31        │ 1.37.0-r32    │ busybox: BusyBox: Information disclosure via unconfigured    │
│               │                 │          │        │                   │               │ HTTP daemon document root                                    │
│               │                 │          │        │                   │               │ https://avd.aquasec.com/nvd/cve-2026-140044                  │
└───────────────┴─────────────────┴──────────┴────────┴───────────────────┴───────────────┴──────────────────────────────────────────────────────────────┘

BACKEND-DEV:

PS C:\Users\krysia\Documents\GitHub\breach-checker> docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ aquasec/trivy:0.76.0 image --severity HIGH,CRITICAL breach-checker-backend:dev --ignore-unfixed  
2026-12-03T07:21:21Z    INFO    [vuln] Vulnerability scanning is enabled
2026-12-03T07:21:21Z    INFO    [secret] Secret scanning is enabled
2026-12-03T07:21:21Z    INFO    [secret] If your scanning is slow, please try '--scanners vuln' to disable secret scanning
2026-12-03T07:21:21Z    INFO    [secret] Please see https://trivy.dev/docs/v0.76/guide/scanner/secret#recommendation for faster secret detection
2026-12-03T07:21:21Z    INFO    Detected OS     family="debian" version="13.7"
2026-12-03T07:21:21Z    INFO    [debian] Detecting vulnerabilities...   os_version="13" pkg_num=87
2026-12-03T07:21:21Z    INFO    Number of language-specific files       num=1
2026-12-03T07:21:21Z    INFO    [python-pkg] Detecting vulnerabilities...
2026-12-03T07:21:21Z    WARN    Using severities from other vendors for some vulnerabilities. Read https://trivy.dev/docs/v0.76/guide/scanner/vulnerability#severity-selection for details.

Report Summary

┌──────────────────────────────────────────────────────────────────────────────────┬────────────┬─────────────────┬─────────┐
│                                      Target                                      │    Type    │ Vulnerabilities │ Secrets │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ breach-checker-backend:dev (debian 13.7)                                         │   debian   │        4        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/blinker-1.9.0.dist-info/METADATA          │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/click-8.5.1.dist-info/METADATA            │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/flask-3.1.2.dist-info/METADATA            │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/iniconfig-2.3.1.dist-info/METADATA        │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/itsdangerous-2.2.0.dist-info/METADATA     │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/METADATA           │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/markupsafe-3.0.4.dist-info/METADATA       │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/packaging-26.4.dist-info/METADATA         │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/pip-25.0.1.dist-info/METADATA             │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/pluggy-1.7.0.dist-info/METADATA           │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/METADATA │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/pygments-2.21.0.dist-info/METADATA        │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/pytest-8.4.2.dist-info/METADATA           │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/werkzeug-3.1.9.dist-info/METADATA         │ python-pkg │        0        │    -    │
└──────────────────────────────────────────────────────────────────────────────────┴────────────┴─────────────────┴─────────┘
Legend:
- '-': Not scanned
- '0': Clean (no security findings detected)


breach-checker-backend:dev (debian 13.7)
========================================
Total: 4 (HIGH: 4, CRITICAL: 0)

┌───────────────┬─────────────────┬──────────┬────────┬─────────────────────────────┬──────────────────────────────────┬────────────────────────────────────────────────────────────┐
│    Library    │  Vulnerability  │ Severity │ Status │      Installed Version      │          Fixed Version           │                           Title                            │
├───────────────┼─────────────────┼──────────┼────────┼─────────────────────────────┼──────────────────────────────────┼────────────────────────────────────────────────────────────┤
│ apt           │ CVE-2026-109518 │ HIGH     │ fixed  │ 3.0.3                       │ 3.0.4                            │ apt: apt: Remote code execution via hard link reuse during │
│               │                 │          │        │                             │                                  │ package download...                                        │
│               │                 │          │        │                             │                                  │ https://avd.aquasec.com/nvd/cve-2026-109518                │
├───────────────┤                 │          │        │                             │                                  │                                                            │
│ libapt-pkg7.0 │                 │          │        │                             │                                  │                                                            │
│               │                 │          │        │                             │                                  │                                                            │
│               │                 │          │        │                             │                                  │                                                            │
├───────────────┼─────────────────┤          │        ├─────────────────────────────┼──────────────────────────────────┼────────────────────────────────────────────────────────────┤
│ libzstd1      │ CVE-2026-124851 │          │        │ 1.5.7+dfsg-1                │ 1.5.7+dfsg-1+deb13u1             │ zstd: Zstandard Information Disclosure via Uninitialized   │
│               │                 │          │        │                             │                                  │ Buffer                                                     │
│               │                 │          │        │                             │                                  │ https://avd.aquasec.com/nvd/cve-2026-124851                │
├───────────────┼─────────────────┤          │        ├─────────────────────────────┼──────────────────────────────────┼────────────────────────────────────────────────────────────┤
│ zlib1g        │ CVE-2026-85091  │          │        │ 1:1.3.dfsg+really1.3.1-1+b1 │ 1:1.3.dfsg+really1.3.1-1+deb13u1 │ zlib: zlib: Heap buffer overflow in gz_vacate() allows     │
│               │                 │          │        │                             │                                  │ arbitrary code execution                                   │
│               │                 │          │        │                             │                                  │ https://avd.aquasec.com/nvd/cve-2026-85091                 │
└───────────────┴─────────────────┴──────────┴────────┴─────────────────────────────┴──────────────────────────────────┴────────────────────────────────────────────────────────────┘


BACKEND-PROD:

PS C:\Users\krysia\Documents\GitHub\breach-checker> docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ aquasec/trivy:0.76.0 image --severity HIGH,CRITICAL breach-checker-backend:prod --ignore-unfixed 
2026-12-03T07:17:38Z    INFO    [vuln] Vulnerability scanning is enabled
2026-12-03T07:17:38Z    INFO    [secret] Secret scanning is enabled
2026-12-03T07:17:38Z    INFO    [secret] If your scanning is slow, please try '--scanners vuln' to disable secret scanning
2026-12-03T07:17:38Z    INFO    [secret] Please see https://trivy.dev/docs/v0.76/guide/scanner/secret#recommendation for faster secret detection
2026-12-03T07:17:44Z    INFO    [python] Licenses acquired from one or more METADATA files may be subject to additional terms. Use `--debug` flag to see all affected packages.
2026-12-03T07:17:44Z    INFO    Detected OS     family="debian" version="13.8"
2026-12-03T07:17:44Z    INFO    [debian] Detecting vulnerabilities...   os_version="13" pkg_num=87
2026-12-03T07:17:44Z    INFO    Number of language-specific files       num=1
2026-12-03T07:17:44Z    INFO    [python-pkg] Detecting vulnerabilities...
2026-12-03T07:17:44Z    WARN    Using severities from other vendors for some vulnerabilities. Read https://trivy.dev/docs/v0.76/guide/scanner/vulnerability#severity-selection for details.

Report Summary

┌──────────────────────────────────────────────────────────────────────────────────┬────────────┬─────────────────┬─────────┐
│                                      Target                                      │    Type    │ Vulnerabilities │ Secrets │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ breach-checker-backend:prod (debian 13.8)                                        │   debian   │        1        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/blinker-1.9.0.dist-info/METADATA          │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/click-8.5.1.dist-info/METADATA            │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/flask-3.1.2.dist-info/METADATA            │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/gunicorn-26.2.0.dist-info/METADATA        │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/itsdangerous-2.2.0.dist-info/METADATA     │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/jinja2-3.1.6.dist-info/METADATA           │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/markupsafe-3.0.4.dist-info/METADATA       │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/pip-25.0.1.dist-info/METADATA             │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/psycopg2_binary-2.9.10.dist-info/METADATA │ python-pkg │        0        │    -    │
├──────────────────────────────────────────────────────────────────────────────────┼────────────┼─────────────────┼─────────┤
│ usr/local/lib/python3.12/site-packages/werkzeug-3.1.9.dist-info/METADATA         │ python-pkg │        0        │    -    │
└──────────────────────────────────────────────────────────────────────────────────┴────────────┴─────────────────┴─────────┘
Legend:
- '-': Not scanned
- '0': Clean (no security findings detected)


breach-checker-backend:prod (debian 13.8)
=========================================
Total: 1 (HIGH: 1, CRITICAL: 0)

┌──────────┬─────────────────┬──────────┬────────┬───────────────────┬──────────────────────┬──────────────────────────────────────────────────────────┐
│ Library  │  Vulnerability  │ Severity │ Status │ Installed Version │    Fixed Version     │                          Title                           │
├──────────┼─────────────────┼──────────┼────────┼───────────────────┼──────────────────────┼──────────────────────────────────────────────────────────┤
│ libzstd1 │ CVE-2026-124851 │ HIGH     │ fixed  │ 1.5.7+dfsg-1      │ 1.5.7+dfsg-1+deb13u1 │ zstd: Zstandard Information Disclosure via Uninitialized │
│          │                 │          │        │                   │                      │ Buffer                                                   │
│          │                 │          │        │                   │                      │ https://avd.aquasec.com/nvd/cve-2026-124851              │
└──────────┴─────────────────┴──────────┴────────┴───────────────────┴──────────────────────┴──────────────────────────────────────────────────────────┘

Do zadanie07.md: linie Total: z czterech skanów obrazów :prod po --pull (z --ignore-unfixed i bez) oraz 1-2 zdania: czy --pull zmienił wynik i dlaczego dla jednego obrazu bardziej niż dla drugiego.

Dla frontendu liczba wykrytych podatności zmalałam z 31 do 13, z kolei w przypadku backendu z 4 do 1. Ta różnica może wynikać z zastosowania --ignore-unfixed i tego, że w samym frontendzie prawdopodobnie znajduje się tu więcej podatności, a pull pobierał najnowszą wersję, która była bardziej modyfikowana.

# ZADANIE 2

✘ Container breach-checker-backend-1  Error dependency backend failed to start                                                                                     5.2s
 ✘ Container breach-checker-frontend-1 not started: condition "service_healthy" of service "backend" not met                                                        0.8s
dependency failed to start: container breach-checker-backend-1 exited (255)

What's next:
    Debug this Compose error with Gordon → docker ai "help me fix this compose error"
PS C:\Users\krysia\Documents\GitHub\breach-checker> docker compose ps -a
NAME                        IMAGE                     COMMAND                  SERVICE    CREATED          STATUS                        PORTS
breach-checker-backend-1    breach-checker-backend    "gunicorn --bind 0.0…"   backend    21 seconds ago   Exited (255) 16 seconds ago   
breach-checker-db-1         postgres:16-alpine        "docker-entrypoint.s…"   db         22 hours ago     Up 15 minutes (healthy)       5432/tcp
breach-checker-frontend-1   breach-checker-frontend   "/docker-entrypoint.…"   frontend   20 seconds ago   Created                       
PS C:\Users\krysia\Documents\GitHub\breach-checker> docker compose logs backend
backend-1  | [2026-12-03 07:28:29 +0000] [1] [INFO] Starting gunicorn 26.2.0
backend-1  | [2026-12-03 07:28:29 +0000] [1] [INFO] Listening at: http://0.0.0.0:5000 (1)
backend-1  | [2026-12-03 07:28:29 +0000] [1] [INFO] Using worker: sync
backend-1  | [2026-12-03 07:28:29 +0000] [1] [ERROR] Unhandled exception in main loop
backend-1  | Traceback (most recent call last):
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/arbiter.py", line 248, in run
backend-1  |     self.manage_workers()
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/arbiter.py", line 701, in manage_workers
backend-1  |     self.spawn_workers()
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/arbiter.py", line 788, in spawn_workers
backend-1  |     self.spawn_worker()
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/arbiter.py", line 729, in spawn_worker
backend-1  |     worker = self.worker_class(self.worker_age, self.pid, self.LISTENERS,
backend-1  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/base.py", line 66, in __init__
backend-1  |     self.tmp = WorkerTmp(cfg)
backend-1  |                ^^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/workertmp.py", line 23, in __init__
backend-1  |     fd, name = tempfile.mkstemp(prefix="wgunicorn-", dir=fdir)
backend-1  |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/tempfile.py", line 350, in mkstemp
backend-1  |     prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
backend-1  |                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/tempfile.py", line 126, in _sanitize_params
backend-1  |     dir = gettempdir()
backend-1  |           ^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/tempfile.py", line 315, in gettempdir
backend-1  |     return _os.fsdecode(_gettempdir())
backend-1  |                         ^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/tempfile.py", line 308, in _gettempdir
backend-1  |     tempdir = _get_default_tempdir()
backend-1  |               ^^^^^^^^^^^^^^^^^^^^^^
backend-1  |   File "/usr/local/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
backend-1  |     raise FileNotFoundError(_errno.ENOENT,
backend-1  | FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/var/tmp', '/usr/tmp', '/app']
PS C:\Users\krysia\Documents\GitHub\breach-checker> 

PO DOPISANIU TMP:

 ✔ Container breach-checker-backend-1  Healthy                                                                                                                      5.8s
 ✔ Container breach-checker-frontend-1 Started                                                                                                                      0.5s
PS C:\Users\krysia\Documents\GitHub\breach-checker> docker compose exec backend touch /etc/test
>> docker compose exec backend touch /tmp/test
>> docker compose exec backend grep CapEff /proc/1/status
>> 
touch: cannot touch '/etc/test': Read-only file system

PO BIND BOUNT:
 ✔ Container breach-checker-frontend-1 Started                                                                                                                      7.8s
PS C:\Users\krysia\Documents\GitHub\breach-checker> docker compose exec backend pytest
========================================================================= test session starts ==========================================================================
platform linux -- Python 3.12.15, pytest-8.4.2, pluggy-1.7.0
rootdir: /app
collected 9 items                                                                                                                                                      

tests/test_check.py .........                                                                                                                                    [100%]

=========================================================================== warnings summary ===========================================================================
../usr/local/lib/python3.12/site-packages/_pytest/cacheprovider.py:475
  /usr/local/lib/python3.12/site-packages/_pytest/cacheprovider.py:475: PytestCacheWarning: cache could not write path /app/.pytest_cache/v/cache/nodeids: [Errno 30] Read-only file system: '/app/.pytest_cache/v/cache/nodeids'
    config.cache.set("cache/nodeids", sorted(self.cached_nodeids))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
===================================================================== 9 passed, 1 warning in 0.46s ==

Przed czym chroni każde z trzech ustawień i czym read_only różni się od USER appuser z zajęć?

Opcja read_only chroni system plików przed dodatkowymi zmianami ze strony osób nieuprawnionych, tzn. bez zastosowania tego systemu osoby mogłyby dowolnie wpływac na program. 

Z kolei cap_drop odbiera wszystkie uprawnienia samemu jądru, więc nic nie będzie się działo w programie samo z siebie, tylko dlatego, że proces ma dostęp do jądra.

Na koniec security_opt dzięki konkretnej instrukcji no-new-privileges sprawia, że proces nie będzie mógł zyskac samodzielnie uprawnień, dzięki temu ograniczamy potencjalne szkody po przejęciu procesu przez osobę nieuprawnioną - bez tego zabezpieczenia mogłaby sobie przecież nadać uprawnienia roota i tym samym doprowadzić do znacznie większych szkód. 

USER appuser stoi po wszystkich instrukcjach, które wymagają uprawnień root - od tego miejsca proces startowy kontenera działa jako appuser. Tym samym znacznie rózni się od read_only, który po prostu chroni przed edycją plików przez osoby nieuprawnione, a USER appuser działa tylko przy tych już posiadających znacznik, że potrzebne są uprawnienia roota.

# ZADANIE 3

docker history sekret-demo:plik

```text
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
e46fb568ab5a   51 seconds ago   RUN /bin/sh -c rm /tmp/klucz.txt # buildkit     8.19kB    buildkit.dockerfile.v0
<missing>      51 seconds ago   RUN /bin/sh -c test -s /tmp/klucz.txt && ech…   4.1kB     buildkit.dockerfile.v0
<missing>      52 seconds ago   COPY klucz.txt /tmp/klucz.txt # buildkit        12.3kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      CMD ["/bin/sh"]                                 0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ADD alpine-minirootfs-3.22.8-x86_64.tar.gz /…   8.97MB    buildkit.dockerfile.v0
```

Odzyskana zawartość pliku "/tmp/klucz.txt"

```text
tajny-klucz-krystyna
```
Dlaczego RUN rm nie usunął sekretu z obrazu i jak należało przekazać ten klucz?

Każda instrukcja Dockerfile tworzy nową, stałą wartwę obrazu, więc RUN rm nie usuwa pliku z tej wczesniejszej wartwy COPY. TO co robi, to ukrycie go w nowej warstwie za pomocą znacznike whiteout, przez co dalej jest w archiwum. Aby bezpiecznie użyć tego klucza podczas budowania, należało przekazać go przez secret mount RUN --mount=type=secret, id=api_key z flagą docker build --secret id=api_key,src=klucz.txt, który udostępnia plik tymczasowo w /run/secrets/ wyłącznie na czas wykonania pojedynczego kroku RUN i nie zapisuje go w żadnej warstwie obrazu.


# ZADANIE DODATKOWE

Przygotuj wariant obrazu backendu na obrazie distroless - gcr.io/distroless/python3-debian13:nonroot. Obrazy distroless zawierają tylko interpreter Pythona i biblioteki systemowe, bez powłoki, menedżera pakietów i podstawowych poleceń, a wariant nonroot działa domyślnie jako użytkownik bez uprawnień root. Tu multi-stage jest konieczny: biblioteki trzeba zainstalować w etapie z pip, a do obrazu distroless skopiować tylko wynik. Wskazówki:

distroless debian13 zawiera Pythona 3.13 - etap instalacji musi używać tej samej wersji (python:3.13-slim),

biblioteki zainstaluj do osobnego katalogu (pip install --target /deps ...) i skopiuj go do obrazu końcowego, ustawiając PYTHONPATH,
obraz ma ustawiony ENTRYPOINT na interpreter Pythona - gunicorna uruchomisz jako moduł: CMD ["-m", "gunicorn", ...],
healthcheck w docker-compose.yml uruchamia python - sprawdź, jak nazywa się interpreter w tym obrazie.
Porównaj z obrazem :prod: rozmiar, wynik skanu Trivy i to, co da się zrobić w działającym kontenerze (docker compose exec backend sh, id, ls). Odpowiedz: jak diagnozować problem w kontenerze bez powłoki (wskazówka: docker compose logs, docker inspect, docker cp) i czy warto przenieść na distroless cały projekt.
