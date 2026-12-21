# pyrig-webapp

<!-- project-status -->
[![CI](https://img.shields.io/github/actions/workflow/status/Winipedia/pyrig-webapp/health-check.yml?label=CI&logo=github)](https://github.com/Winipedia/pyrig-webapp/actions/workflows/health-check.yml)
[![CD](https://img.shields.io/github/actions/workflow/status/Winipedia/pyrig-webapp/release.yml?label=CD&logo=github)](https://github.com/Winipedia/pyrig-webapp/actions/workflows/release.yml)
[![ProjectTester](https://codecov.io/gh/Winipedia/pyrig-webapp/branch/main/graph/badge.svg)](https://codecov.io/gh/Winipedia/pyrig-webapp)
[![SecurityPracticesChecker](https://api.scorecard.dev/projects/github.com/Winipedia/pyrig-webapp/badge)](https://scorecard.dev/viewer/?uri=github.com/Winipedia/pyrig-webapp)
[![Best Practices](https://www.bestpractices.dev/en/projects?as=badge&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp)](https://www.bestpractices.dev/en/projects?as=entry&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp)
[![Baseline](https://www.bestpractices.dev/en/projects?as=baseline&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp)](https://www.bestpractices.dev/en/projects?as=entry&url=https%3A%2F%2Fgithub.com%2FWinipedia%2Fpyrig-webapp)
<!-- code-quality -->
[![ByteOrderMarkerFormatter](https://img.shields.io/badge/BOM-fix--byte--order--marker-orange)](https://prek.j178.dev/reference/built-in-hooks/#fix-byte-order-marker)
[![CICDLinter](https://img.shields.io/badge/CI/CD-actionlint-blue)](https://github.com/rhysd/actionlint)
[![CICDSecurityChecker](https://img.shields.io/badge/%F0%9F%8C%88-zizmor-white?labelColor=white)](https://github.com/zizmorcore/zizmor)
[![CaseConflictChecker](https://img.shields.io/badge/case--conflict-check--case--conflict-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-case-conflict)
[![CodeAnalyzer](https://img.shields.io/badge/code--analysis-CodeQL-181717?logo=github)](https://codeql.github.com/docs/)
[![ComposeLinter](https://img.shields.io/badge/containers-compose--lint-blue)](https://tmatens.github.io/compose-lint)
[![ContainerfileLinter](https://img.shields.io/badge/containers-hadolint-blue)](https://github.com/hadolint/hadolint)
[![DeadCodeChecker](https://img.shields.io/badge/dead--code-vulture-blue)](https://github.com/jendrikseipp/vulture)
[![DependencyChecker](https://img.shields.io/badge/dependencies-deptry-blue)](https://github.com/osprey-oss/deptry)
[![EndOfFileFormatter](https://img.shields.io/badge/EOF-end--of--file--fixer-orange)](https://prek.j178.dev/reference/built-in-hooks/#end-of-file-fixer)
[![EndOfLineFormatter](https://img.shields.io/badge/EOL-mixed--line--ending-orange)](https://prek.j178.dev/reference/built-in-hooks/#mixed-line-ending)
[![FuzzTester](https://img.shields.io/badge/fuzzing-hypothesis-blue)](https://hypothesis.readthedocs.io/en/latest/)
[![JSONFormatter](https://img.shields.io/badge/JSON-pretty--format--json-orange)](https://prek.j178.dev/reference/built-in-hooks/#pretty-format-json)
[![JSONLinter](https://img.shields.io/badge/JSON-check--json-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-json)
[![LargeFileChecker](https://img.shields.io/badge/large--files-check--added--large--files-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-added-large-files)
[![MarkdownLinter](https://img.shields.io/badge/Markdown-rumdl-darkgreen)](https://github.com/rvben/rumdl)
[![MergeConflictChecker](https://img.shields.io/badge/merge--conflict-check--merge--conflict-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-merge-conflict)
[![ModuleTestNamingChecker](https://img.shields.io/badge/test--naming-name--tests--test-blue)](https://github.com/pre-commit/pre-commit-hooks#name-tests-test)
[![PythonLinter](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![PythonOrderLinter](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Winipedia/pyorder/main/docs/assets/badge.json)](https://github.com/Winipedia/pyorder)
[![SecretsChecker](https://img.shields.io/badge/secrets-detect--secrets-blue)](https://github.com/Yelp/detect-secrets)
[![SecurityChecker](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)
[![ShellFormatter](https://img.shields.io/badge/shell-shfmt-orange)](https://github.com/mvdan/sh)
[![ShellLinter](https://img.shields.io/badge/shell-shellcheck-blue)](https://github.com/koalaman/shellcheck)
[![SpellChecker](https://img.shields.io/badge/spell--check-typos-blue)](https://github.com/crate-ci/typos)
[![TOMLLinter](https://img.shields.io/badge/TOML-tombi-blueviolet)](https://github.com/tombi-toml/tombi)
[![TrailingWhitespaceFormatter](https://img.shields.io/badge/whitespace-trailing--whitespace-orange)](https://prek.j178.dev/reference/built-in-hooks/#trailing-whitespace)
[![TypeChecker](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ty/main/assets/badge/v0.json)](https://github.com/astral-sh/ty)
[![XMLLinter](https://img.shields.io/badge/XML-check--xml-blue)](https://prek.j178.dev/reference/built-in-hooks/#check-xml)
[![YAMLLinter](https://img.shields.io/badge/YAML-ryl-red)](https://github.com/owenlamont/ryl)
<!-- tooling -->
[![ContainerEngine](https://img.shields.io/badge/podman-892CA0?logo=podman)](https://github.com/podman-container-tools/podman)
[![Host](https://img.shields.io/badge/ubuntu-E95420?logo=ubuntu&logoColor=white)](https://ubuntu.com/server/docs/)
[![PackageManager](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Pyrigger](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Winipedia/pyrig/main/docs/assets/badge.json)](https://github.com/Winipedia/pyrig)
[![RemoteVersionController](https://img.shields.io/github/stars/Winipedia/pyrig-webapp?style=social)](https://github.com/Winipedia/pyrig-webapp)
[![VersionControlHookManager](https://raw.githubusercontent.com/j178/prek/master/docs/assets/badge.svg)](https://github.com/j178/prek)
[![VersionController](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)](https://git-scm.com)
[![WebAppFramework](https://img.shields.io/badge/reflex-1C1C1E?logo=reflex&logoColor=white)](https://github.com/reflex-dev/reflex)
[![WebServer](https://img.shields.io/badge/caddy-0059D1?logo=caddy&logoColor=22B638)](https://github.com/caddyserver/caddy)
<!-- project-info -->
[![ContainerRegistry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fghcr-badge.elias.eu.org%2Fapi%2FWinipedia%2Fpyrig-webapp%2Fpyrig-webapp&query=downloadCount&label=GHCR&logo=github&logoColor=white&color=black)](https://github.com/Winipedia/pyrig-webapp/pkgs/container/pyrig-webapp)
[![DocsBuilder](https://img.shields.io/badge/Documentation-zensical-326CE5)](https://Winipedia.github.io/pyrig-webapp)
[![PackageIndex](https://img.shields.io/pypi/v/pyrig-webapp?logo=pypi&logoColor=white)](https://pypi.org/project/pyrig-webapp)
[![ProgrammingLanguage](https://img.shields.io/pypi/pyversions/pyrig-webapp)](https://www.python.org)
[![License](https://img.shields.io/github/license/Winipedia/pyrig-webapp)](https://github.com/Winipedia/pyrig-webapp/blob/main/LICENSE)

---

> A pyrig plugin to build web applications.

---

## Overview

pyrig-webapp is a [pyrig](https://github.com/Winipedia/pyrig) plugin that
scaffolds a [Reflex](https://github.com/reflex-dev/reflex) web application and
packages it with a [Caddy](https://github.com/caddyserver/caddy) reverse proxy
for local or production use.

## Requirements

- **Dependencies** — meet pyrig's requirements and those of
  [pyrig-containers](https://github.com/Winipedia/pyrig-containers).
- **Host** — an Ubuntu-compatible environment is required for local development.
  Deployment requires a working and configured Ubuntu host.
- **Ports** — Compose publishes ports 8080 and 8443 by default and binds them to
  `BIND_IP` (default `127.0.0.1`). Deployment must set it to the host interface
  address receiving forwarded traffic. To use ports 80 and 443 locally, you may
  run `bash scripts/host/forward-ports.sh` on a compatible host.
- **GitHub Actions deployment** — configure the `SSH_HOST`, `SSH_USER`,
  `SSH_PRIVATE_KEY`, `SITE_ADDRESS`, and `BIND_IP` secrets.

## What it adds

- **Reflex application** — a starter app module and `rxconfig.py` are generated
  for the project. The default page displays “Hello, World!” and can be
  customized in the generated app module.
- **Framework tooling** — Reflex is added as a runtime dependency, its generated
  files are ignored by version control, and pyrig compiles the app during project
  initialization and in a pre-push hook.
- **Caddy configuration** — a `caddy/Caddyfile` reverse-proxies requests to the
  Reflex application. `SITE_ADDRESS` configures the site address; it defaults
  to `localhost` for local development.
- **Container configuration** — the Containerfile uses `reflex` as its entrypoint
  and production run arguments as its default command. Compose runs the app
  alongside Caddy, with health checks, persistent Caddy data, and HTTP,
  HTTPS, and HTTP/3 ports published on higher host ports 8080 and 8443.
- **Host and deployment** — generated scripts configure an Ubuntu host and
  forward standard web ports. Host setup replaces the IPv4 and IPv6 INPUT rules
  and assumes SSH on port 22. Release workflows publish the container image and
  deploy it to the host over SSH.

## Usage

```bash
uv add pyrig-webapp --dev
uv run pyrig sync
```

After synchronization, edit the generated app module to build your application.
Start the application and proxy together from the project root:

```bash
bash scripts/compose-up.sh build
# or to use the published image
bash scripts/compose-up.sh pull
```

## Documentation

Full documentation is available on the [documentation site](https://Winipedia.github.io/pyrig-webapp).
