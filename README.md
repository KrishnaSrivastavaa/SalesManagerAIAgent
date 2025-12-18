# Email Agent Orchestration

A small multi-agent email workflow built using the OpenAI Agents SDK.  
This project focuses on **agent orchestration**, **explicit handoffs**, and **termination control** rather than prompt engineering alone.

---

## Overview

This repository contains a simple but realistic multi-agent system that generates, selects, formats, and sends a cold sales email.

The emphasis of this project is on:
- defining clear agent responsibilities
- enforcing deterministic handoffs
- preventing infinite agent loops through explicit termination rules

---

## How It Works

The system is composed of four main components:

### 1. Sales Agents
- Generate cold sales email drafts in different styles
- Each agent specializes in a specific tone:
  - professional
  - engaging
  - concise

### 2. Sales Manager Agent
- Calls each sales agent exactly once
- Compares the generated drafts
- Selects the best email
- Outputs the selected email as structured data
- Hands off execution responsibility

### 3. Email Manager Agent
- Receives the selected email
- Generates a subject line
- Converts the email body to HTML
- Sends the email using SendGrid

### 4. Entry Point
- Orchestrates the full workflow using async execution

---

## Why This Project Exists

Most agent tutorials focus on generation but avoid harder problems such as:
- termination conditions
- agent looping
- responsibility boundaries
- handoff reliability

This project intentionally explores those challenges in a minimal setup.

---

## Key Learnings

- Agents do not stop automatically when a task “sounds complete”
- Handoffs alone are not termination signals
- Explicit constraints are required to prevent infinite loops
- Reliable agents depend more on control than autonomy

---

## Tech Stack

- Python
- OpenAI Agents SDK
- SendGrid API
- Async execution (`asyncio`)
- Environment-based configuration

---

## Project Structure

