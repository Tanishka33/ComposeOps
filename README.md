Add these commands in your README so anyone can run the project easily.

# ComposeOps Activity Logger — Run Instructions

## 1. Clone Repository

```bash
git clone <YOUR_GITHUB_REPO_URL>
```

---

## 2. Move Into Project Folder

```bash
cd composeops-logger
```

---

## 3. Start Docker Compose Project

Build images and start containers:

```bash
docker compose up --build
```

---

## 4. Scale Backend Containers

Run 3 backend containers:

```bash
docker compose up --build --scale backend=3
```

---

# Application URLs

## Main Activity Logger

```text
http://localhost:8080
```

Use this page to:

* add activities
* view container/environment details

---

## Log Viewer

```text
http://localhost:8080/view
```

Use this page to:

* view logs from all backend containers
* observe scaling behavior
* see separate logs for each container

---

# Useful Docker Commands

## View Running Containers

```bash
docker compose ps
```

---

## View Logs

```bash
docker compose logs
```

---

## Stop Containers

```bash
docker compose down
```

---

## Stop Containers + Remove Logs Volume/Data

```bash
docker compose down -v
```

---

# Project Features

* Docker Compose orchestration
* Multi-container architecture
* Scaling support
* Reverse proxy with Nginx
* Shared bind-mounted logs
* Healthchecks
* Restart policies
* Environment variables
* Persistent logging
* Container-aware logging system

```
```
