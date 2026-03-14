# MARL Arena

A minimal experimental environment for **Multi-Agent Reinforcement Learning (MARL)** based on a pursuit-evasion scenario.

The project simulates a simple world where multiple agents interact with each other while pursuing conflicting objectives.

Currently the environment contains:

- **Hunters** whose objective is to capture the target.
- **A Hider** whose objective is to survive as long as possible.

This project is designed as a **research playground for emergent behavior in multi-agent systems**.

---

# Project Goals

The objective of this project is to explore:

- Multi-Agent Reinforcement Learning (MARL)
- Cooperative vs Competitive agents
- Emergent strategies
- Agent coordination
- Pursuit–evasion dynamics

Future versions will incorporate learning algorithms such as:

- PPO
- MADDPG
- Self-play training
- Neural network policies

---

# Current Features

Current prototype includes:

- Grid-based world simulation
- Multiple agents
- Random movement policies
- Capture detection
- Episode termination conditions
- Console visualization of the environment

---

# Environment Description

The environment consists of:

- A rectangular grid world
- Two **hunter agents**
- One **hider agent**

Game rules:

- Hunters attempt to **capture the hider**
- The hider attempts to **survive until the time limit**
- If a hunter reaches the same position as the hider, the episode ends

---

# Project Structure
