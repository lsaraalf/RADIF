# RADIF
RADIF | AI-Powered Field Medic and Medical Evacuation Decision Support System for Conflict Zones.
# RADIF | رَديف

### AI-Powered Field Medic and Medical Evacuation Decision Support System for Conflict Zones

**Shaqra University | Department of Computer Science**  
**Graduation Project | 2026–2027**

## Project Overview

RADIF is an AI-powered, offline-first decision support system designed to assist military field medics in casualty assessment, injury documentation, vital-sign reassessment, and medical evacuation review in environments with limited internet connectivity.

## Key Features

- AI-based visible injury detection.
- Casualty registration and documentation.
- Manual vital-sign recording.
- Reassessment and deterioration alerts.
- Medical review prioritization.
- Medical evacuation decision support.
- Physician consultation requests.
- Offline data storage and synchronization.

## GP1 Achievements

- Requirements analysis and system design.
- Questionnaire involving 120 respondents.
- Preliminary YOLOv8n model training.
- Model export to ONNX format.
- Offline browser-based inference experiments.
- Local data storage experiments.
- Deferred consultation synchronization experiments.
- Preliminary user interface prototype.

## Preliminary Model Results

| Metric | Validation Result |
|---|---:|
| Precision | 72.9% |
| Recall | 74.7% |
| mAP@50 | 81.1% |

## Technologies

- Python
- YOLOv8n
- ONNX Runtime Web
- HTML, CSS, JavaScript
- Progressive Web Application (PWA)
- IndexedDB
- Service Workers
- Flask and PostgreSQL (planned for GP2)

## Project Team

- Sara Alfulih
- Razan Alhoshan
- Rahaf Alslimy
- Norah Aldugilbi
- Norah Al-Shaibani

**Supervisor:** Dr. Turkea Aljuaid

## Project Status

GP1: Analysis, design, and preliminary technical experiments.

GP2: System implementation, integration, testing, and evaluation.

## Disclaimer

RADIF is an academic research prototype. It is not clinically validated and is not intended to replace professional medical judgment or independently make diagnostic, treatment, or evacuation decisions.



## Running the Offline Prototype

### Requirements

- Python 3
- Google Chrome or Microsoft Edge

### Installation and Execution

1. Download or clone the repository:

   ```bash
   git clone https://github.com/lsaraalf/RADIF.git
   ```

2. Navigate to the prototype directory:

   ```bash
   cd RADIF/RADIF-Offline
   ```

3. Start the local server:

   ```bash
   python server.py
   ```

4. Open the following address in your browser:

   http://127.0.0.1:8765

### Offline Features

The GP1 prototype demonstrates:

- Local AI injury detection using ONNX Runtime.
- Offline access after initial loading and caching.
- Local casualty record storage.
- Queued medical consultation requests.
- Deferred consultation delivery after reconnection.

The trained ONNX model and runtime files are included in the repository.

### Project Status

This prototype was developed during Graduation Project I
(GP1) to demonstrate technical feasibility.

Full system implementation, integration, security testing,
and clinical evaluation remain part of future development.

The prototype is intended for academic demonstration
and is not approved for clinical use.

## AI Model Training

The GP1 training notebook includes the dataset preparation, YOLOv8n training, validation results, and ONNX model export.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lsaraalf/RADIF/blob/main/RADIF_Model_Training.ipynb)

Note: A valid Roboflow API key is required to rerun dataset downloading and model training.
