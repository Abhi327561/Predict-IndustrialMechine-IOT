# PredictX Industrial AI

> **Industrial Machine Failure Prediction Platform** — IoT vibration, temperature, and sound sensors stream machine data to a cloud platform where a deep learning model predicts potential failures, and a secure industrial dashboard displays maintenance alerts and performance analytics.

![Dashboard Preview](https://img.shields.io/badge/Status-Demo%20Ready-brightgreen)
![Next.js](https://img.shields.io/badge/Frontend-Next.js%2016-black)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![Docker](https://img.shields.io/badge/DevOps-Docker%20%2B%20Jenkins-2496ED)
![MQTT](https://img.shields.io/badge/Messaging-HiveMQ%20MQTT-FF6600)

---

## 📌 Project Overview

PredictX is a full-stack Industrial IoT AI platform built for real-time machine health monitoring and predictive maintenance. It integrates IoT sensor data (via MQTT), a statistical deep learning–inspired anomaly detection engine, an NLP-powered AI chatbot, and a premium dark industrial dashboard — all containerized with Docker and automated via Jenkins CI/CD.

---

## 🏗️ System Architecture

```
[IoT Sensors] → [HiveMQ MQTT Broker] → [FastAPI Backend]
                                              ↓
                                   [Anomaly Detection Engine]
                                              ↓
                              [WebSocket] → [Next.js Dashboard]
                                              ↓
                                     [AI Chatbot (NLP)]
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Next.js 16, TypeScript, Tailwind CSS, Chart.js, Framer Motion, Zustand, React Query |
| **Backend** | FastAPI, Pydantic, Uvicorn, Python 3.11 |
| **Auth** | JWT (python-jose + passlib) |
| **Messaging** | HiveMQ Cloud MQTT (paho-mqtt) |
| **AI / ML** | Statistical anomaly detection (Z-score + Sigmoid), Scikit-learn, NumPy |
| **DevOps** | Docker, Docker Compose, Jenkins |
| **Storage** | In-memory mock data (JSON) — Cloud DB ready |

---

## 📁 Project Structure

```
PredictX-Industrial-IOT-AI/
├── backend/                        # FastAPI Python backend
│   ├── app/
│   │   ├── core/
│   │   │   ├── config.py           # Settings + HiveMQ config
│   │   │   └── security.py         # JWT + password hashing
│   │   ├── routers/
│   │   │   ├── auth.py             # Login endpoint
│   │   │   ├── sensors.py          # Sensor data endpoints
│   │   │   ├── machines.py         # Machine management
│   │   │   ├── predictions.py      # AI failure predictions
│   │   │   ├── analytics.py        # Analytics summary
│   │   │   ├── reports.py          # Report generation
│   │   │   ├── users.py            # User management
│   │   │   └── chatbot.py          # NLP AI chatbot endpoint
│   │   ├── services/
│   │   │   ├── mock_data.py        # Mock sensor/machine data
│   │   │   ├── mqtt_service.py     # HiveMQ MQTT subscriber
│   │   │   └── prediction_service.py # Anomaly detection engine
│   │   ├── schemas/                # Pydantic request/response models
│   │   └── main.py                 # App entry point + WebSocket
│   ├── Dockerfile
│   └── requirements.txt
│
├── industrial-iot/                 # Next.js frontend
│   ├── app/
│   │   ├── page.tsx                # Main dashboard
│   │   ├── live-monitoring/        # Live sensor telemetry
│   │   ├── machines/               # Machine overview
│   │   ├── predictive-alerts/      # AI-generated alerts
│   │   ├── analytics/              # Trend charts
│   │   ├── users/                  # User management
│   │   └── settings/               # App settings
│   ├── components/
│   │   ├── layout/
│   │   │   ├── app-shell.tsx       # Global layout wrapper
│   │   │   ├── sidebar.tsx         # Navigation sidebar
│   │   │   └── header.tsx          # Top header + clock
│   │   └── dashboard/
│   │       ├── ChatBot.tsx         # AI chatbot UI
│   │       ├── machine-card.tsx    # Machine status card
│   │       ├── sensor-card.tsx     # Sensor telemetry card
│   │       └── prediction-panel.tsx # DL risk panel
│   ├── hooks/                      # React Query data hooks
│   ├── services/api.ts             # Axios API client
│   ├── types/index.ts              # TypeScript interfaces
│   └── Dockerfile
│
├── docker-compose.yml              # Multi-service orchestration
├── Jenkinsfile                     # CI/CD pipeline
└── README.md
```

---

## ✅ Features Implemented

### 6.1 — Industrial Dashboard
- Secure dark industrial SaaS UI
- Real-time telemetry cards (sound, vibration, temperature)
- Machine overview with status, RPM, temperature, vibration, failure chance
- Responsive sidebar navigation with 7 pages

### 6.2 — IoT Integration (MQTT)
- HiveMQ MQTT broker integration via `paho-mqtt`
- Backend subscribes to topic: `predictx/industrial/sensors`
- Auto-fallback to mock data when no physical sensor is publishing
- WebSocket streams telemetry to the frontend every 1 second

### 6.3 — Deep Learning Prediction Engine
- Statistical anomaly detection service (`prediction_service.py`)
- Z-score based vibration anomaly scoring
- Sigmoid probability calculation for failure risk
- Temperature stress factor integrated into final probability
- Risk panel shows: Bearing Wear (82%), Shaft Misalignment (57%), Overheat (33%), Motor Failure (19%)

### 6.4 — Cloud Data Pipeline & Visualization
- Analytics page with trend charts (uptime, temperature, vibration, downtime causes, cost)
- Chart.js powered data visualizations
- Backend analytics endpoints serving structured data

### 6.5 — Scalable Backend & Role-Based System
- FastAPI with modular router architecture
- JWT authentication with token stored in `localStorage`
- User roles displayed (Admin, Engineer, Operator, Viewer)
- All protected API endpoints validated via JWT

### 6.6 — Secure Communication
- JWT-based API authentication
- MQTT TLS support (configurable via environment variable)
- CORS configured for secure cross-origin requests

### 6.7 — NLP AI Chatbot
- Floating chatbot UI in bottom-right of every dashboard page
- Context-aware responses about: machine status, failure probability, active alerts, sensor readings, maintenance schedule
- Backend NLP endpoint at `POST /api/ai/chat`

### DevOps
- **Docker**: Both services containerized with multi-stage builds
- **Docker Compose**: Single command to run the full platform
- **Jenkins**: CI/CD pipeline with build, test, and dockerize stages

---

## 🚀 Getting Started

### Prerequisites
- Node.js 18+
- Python 3.9+
- Docker + Docker Compose (recommended)

---

### Option A — Docker (Recommended)

```bash
# From the project root:
docker-compose up --build
```

| Service | URL |
|---|---|
| Dashboard | http://localhost:3000 |
| API + Swagger Docs | http://localhost:8000/docs |
| API Health | http://localhost:8000/health |

---

### Option B — Manual (Two Terminals)

**Terminal 1 — Backend:**
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

**Terminal 2 — Frontend:**
```bash
cd industrial-iot
npm install
npm run dev
```

---

## 🔐 Demo Credentials

| Field | Value |
|---|---|
| Email | `ava@predictx.ai` |
| Password | `admin123` |
| Role | Admin |

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/login` | JWT login |
| `GET` | `/api/machines` | List machines |
| `GET` | `/api/sensors/live` | Live sensor readings |
| `GET` | `/api/sensors/history` | Historical data |
| `GET` | `/api/predict/failure` | Failure risk predictions |
| `GET` | `/api/predict/alerts` | Active predictive alerts |
| `GET` | `/api/analytics` | Analytics summary |
| `POST` | `/api/ai/chat` | NLP chatbot response |
| `GET` | `/health` | Backend health check |
| `WS` | `/ws/telemetry` | Real-time WebSocket stream |

---

## 📡 HiveMQ MQTT Integration

| Setting | Value |
|---|---|
| Broker | `broker.hivemq.com` |
| Port | `1883` |
| Topic | `predictx/industrial/sensors` |
| TLS | Configurable via `MQTT_USE_TLS` env var |

**Expected MQTT payload format:**
```json
{
  "sound": 72.0,
  "vibration": 4.1,
  "temperature": 71.0
}
```

---

## 🤖 AI Chatbot — Sample Queries

| You ask | Chatbot answers |
|---|---|
| *"What is the status?"* | Machine status, vibration, temperature, failure % |
| *"What are the active alerts?"* | Critical and high severity alerts |
| *"When is next maintenance?"* | Schedule and recommended tasks |
| *"What is the failure probability?"* | Detailed prediction with trend analysis |
| *"Show sensor readings"* | Live sound, vibration, temperature values |

---

## 🗺️ Roadmap

- [ ] Physical IoT sensor integration (Raspberry Pi / Arduino → MQTT)
- [ ] Trained LSTM/Autoencoder neural network model
- [ ] Cloud database persistence (Supabase / PostgreSQL)
- [ ] Full role-based access control (RBAC)
- [ ] TLS encrypted MQTT with device certificates
- [ ] Email/SMS alert notifications
- [ ] Multi-machine support beyond Conveyor-07
