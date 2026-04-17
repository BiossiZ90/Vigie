# 🛡️ Vigie — Système de surveillance et de défense SSH en temps réel

![Status](https://img.shields.io/badge/Statut-En%20développement-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/Licence-MIT-green?style=for-the-badge)
![Platform](https://img.shields.io/badge/Plateforme-Linux-black?style=for-the-badge&logo=linux)

> **Vigie** surveille, détecte et neutralise les tentatives d'intrusion SSH en temps réel.  
> Un œil ouvert. En permanence.

---

## 🎯 Objectif du projet

**Vigie** est un système complet de cybersécurité développé dans le cadre d'une montée en compétences en sécurité offensive et défensive. Il analyse les logs système, détecte les comportements suspects, bloque automatiquement les attaquants et affiche tout dans un dashboard web interactif.

---

## ⚙️ Fonctionnalités

### ✅ Disponibles
- 🔍 Analyse des logs SSH (`/var/log/auth.log`)
- 🚨 Détection des tentatives de bruteforce
- 📝 Journalisation des alertes

### 🔜 En cours de développement
- 🚫 Blocage automatique des IPs suspectes via `iptables`
- 📊 Dashboard web en temps réel
- 🗺️ Géolocalisation des attaquants sur carte interactive
- 📬 Alertes par Telegram / Email
- 📈 Statistiques et historique des attaques

---

## 🗂️ Structure du projet

```
Vigie/
├── backend/            # Scripts Python de surveillance et défense
│   └── ssh_monitor.py  # Détection des tentatives SSH
├── frontend/           # Dashboard web (HTML/CSS/JS)
├── logs/               # Fichiers de logs générés
├── README.md
├── .gitignore
└── LICENCE
```

---

## 🛠️ Technologies utilisées

| Composant | Technologie |
|-----------|------------|
| Détection | Python 3 |
| Système cible | Kali Linux |
| Blocage IPs | iptables |
| Dashboard | HTML / CSS / JavaScript |
| Alertes | Telegram Bot API |

---

## 🚀 Installation

```bash
# Cloner le dépôt
git clone https://github.com/BiossiZ90/Vigie.git
cd Vigie

# Lancer la surveillance
python3 backend/ssh_monitor.py
```

---

## 👤 Auteur

**BiossiZ90** — Passionné de cybersécurité, en formation continue.  
🔗 [LinkedIn](https://www.linkedin.com/in/zo%C3%A9-biossi/) | 🐙 [GitHub](https://github.com/BiossiZ90)

---

> *"La meilleure défense, c'est de savoir qu'on est attaqué."*
