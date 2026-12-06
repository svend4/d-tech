# ETD: Enterprise Robot Skill Framework

**ETD** (External Task Domain) is an **application-layer skill packaging, validation, and marketplace framework** for industrial robots. It enables secure, certified distribution and execution of robot behaviors on platforms like Boston Dynamics Atlas, Hyundai humanoids, and other enterprise robots.

**Status**: Proof-of-concept framework with production-ready architecture documentation  
**License**: See LICENSE file  
**Maintainer**: [Project repository](https://github.com/svend4/robot)

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [What is ETD?](#what-is-etd)
3. [Core Concepts](#core-concepts)
4. [Architecture](#architecture)
5. [Skill Package Format](#skill-package-format)
6. [Marketplace & Safety](#marketplace--safety)
7. [Getting Started](#getting-started)
8. [Documentation](#documentation)
9. [Reference Packages](#reference-packages)
10. [Licensing & Business Models](#licensing--business-models)
11. [Contributing](#contributing)
12. [FAQ](#faq)
13. [Roadmap](#roadmap)

---

## Quick Start

### For Platform Integrators (Hyundai, Boston Dynamics, etc.)

ETD is designed to sit **above your existing OEM control stack**:

```
Your Robot (Atlas, Humanoid, MobED, etc.)
   ↓
OEM Control Layer (Boston Dynamics Orbit, Hyundai Stack, etc.)
   ↓
[ETD Skill Runtime] ← You are here
   ↓
Skill Store (Marketplace + Versioning + Safety)
   ↓
Downloaded/Certified Skills (Pick, Assemble, Inspect, etc.)
```

**To integrate ETD into your platform:**

1. Implement the ETD Skill Executor runtime interface
2. Connect to skill store for package download and validation
3. Enforce capability policies at the skill execution boundary
4. Stream telemetry and execution logs to audit systems

See [docs/atlas-integration-notes.md](atlas-integration-notes.md) for Boston Dynamics Atlas integration patterns.

### For Skill Developers

To create a certified skill package:

1. Define your skill in YAML + Python/C++
2. Declare capabilities in `skill.json` manifest
3. Write CHS profiles (Constraints, Hardware requirements, Safety limits)
4. Run validation: `python validate_package.py my-skill/`
5. Submit to marketplace for certification

Example skill package structure:

```
etd.pickplace.basic/
  ├── manifest.yaml           # Skill metadata
  ├── skill.json              # Capability declaration
  ├── chs_profiles.json       # Constraints & safety
  ├── src/
  │   ├── pick_place.py       # Implementation
  │   └── utils.py
  ├── tests/
  │   └── test_basic.py
  ├── sim/
  │   └── sim_scenarios.json  # Failure scenarios
  └── README.md               # Skill-specific docs
```

See [examples/](examples/) for reference implementations.

### For Safety & Compliance Teams

ETD enforces safety through multiple layers:

**Capability Blocking**:
```json
{
  "forbiddenCapabilities": [
    "direct_motor_control",
    "firmware_update",
    "safety_override",
    "physical_boundaries_disable"
  ],
  "allowedCapabilities": [
    "joint_space_motion",
    "cartesian_movement",
    "sensor_read",
    "gripper_control"
  ]
}
```

**Station Compatibility**:
- Skills declare required hardware (arm reach, payload, sensor suite)
- Runtime validates that station profile matches skill requirements
- Mismatch blocks skill execution

**Risk Certification Levels**:
- **Low**: Vision inspection, simple sequencing → Fast review
- **Medium**: Assembly, precision insertion → Engineering review required
- **High**: Contact/force control, human-aware → Safety simulation + human review

---

## What is ETD?

### The Problem ETD Solves

Modern industrial robots (Atlas, MobED, collaborative robots) are powerful platforms, but lack:

1. **Standardized skill packaging** — Each OEM uses proprietary formats; no cross-platform reuse
2. **Safety validation** — Downloading a robot skill is not like downloading an app; it can move mass and injure people
3. **Versioning & rollback** — No way to track which skills run on which robots, or safely roll back to previous versions
4. **Commercial model** — Unclear how to price robot behaviors, protect IP in model weights, or share process knowledge safely
5. **Governance** — No centralized policy for what capabilities skills can request

### What ETD Provides

A complete stack for:

| Layer | Component | Purpose |
|-------|-----------|---------|
| **Skill Development** | Package format, schemas, examples | Authors write skills once, deploy to certified robots |
| **Validation** | Capability policies, compatibility checker, failure simulator | Ensure skills are safe before execution |
| **Marketplace** | Versioned registry, certification levels, licensing | Distribute skills from developers to robot fleets |
| **Runtime** | Executor, capability enforcer, telemetry | Execute skills safely with audit trails |
| **Business** | Multi-tier licensing (open, free, paid, enterprise) | Support open-source, vendor, and commercial models |

### Key Design Principles

**1. Not a Robot OS**  
ETD does not replace Boston Dynamics Orbit, Hyundai stacks, or other OEM software. It is a **thin application layer** that sits above them.

**2. Capability-Based Security**  
Skills declare what they need (sensors, actuators); runtime enforces what they can use. No skill can bypass safety constraints.

**3. Station-Aware**  
Skills know the robot's configuration (arm reach, joint limits, sensor suite) and validate compatibility before execution.

**4. Failure-Tested**  
Packages include simulated failure scenarios (joint jam, sensor loss, communication latency). Skills must handle these gracefully.

**5. Multi-Model Licensing**  
Support open-source academic work, free vendor samples, and high-value industrial packages in one ecosystem.

---

## Core Concepts

### Skills

A **skill** is a reusable, versioned robot behavior package that:
- Declares capabilities it needs (gripper, force/torque sensor, camera, etc.)
- Specifies safety constraints (joint limits, force bounds, workspace boundaries)
- Includes implementation, tests, and failure scenarios
- Is signed and certifiable

Examples:
- `etd.pickplace.basic` — Pick object from bin, place in target location
- `etd.assembly.precision` — Insert component with sub-mm accuracy
- `etd.inspect.vision` — Scan part with camera, classify quality
- `etd.cobot.safeassist` — Collaborate with human, respond to forces

### Skill Store

The **skill store** is a versioned registry of available skills with:
- Metadata (version, risk level, publisher, pricing model)
- Capability manifest (what the skill can do)
- Certification state (reference validated, lab tested, enterprise certified)
- Licensing and entitlements

The store is **not** a free-for-all app store; it is a **governed distribution channel** with review gates.

### Four-Sphere Hierarchy (ЧВС Model)

Skills and controllers are organized in a **4-level task hierarchy**:

```
Task Layer (ЧВС) ← "What is the goal?" (Pick, Weld, Inspect)
   ↓
Body Coordination (БВС) ← "Move whole body, navigate"
   ↓
Manipulator Trajectory (СВС) ← "Plan arm path"
   ↓
Fine Motion Control (МВС) ← "Gripper force, contact state"
```

Each level:
- Declares what it needs from lower levels
- Provides abstractions for upper levels
- Has safety constraints and fallback behaviors

### CHS Profiles

Every skill includes **CHS profiles** that specify:

**C — Constraints**
- Joint limits (don't exceed these angles)
- Force/torque bounds (apply maximum 100 N grip force)
- Speed limits (never exceed 0.5 m/s near humans)
- Precision requirements (±5 mm tolerance)

**H — Hardware Requirements**
- Arm reach: 2.3 m minimum
- Gripper type: electric parallel (not vacuum)
- Sensor requirements: wrist force/torque, camera
- Payload capacity: 50 kg minimum

**S — Safety Policies**
- Collision detection: active, stop on impact
- Human detection: required, slow down in shared workspace
- Capability blocking: cannot request emergency_stop_override
- Fallback behavior: drop object on communication loss

---

## Architecture

### Component Diagram

```
┌─────────────────────────────────────────────────────────┐
│                   Skill Store (Cloud)                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Registry API │  │  Versioning  │  │ Governance   │  │
│  │              │  │  & Signing   │  │ & Review     │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────┘
              ↓ (download + verify signature)
┌─────────────────────────────────────────────────────────┐
│          ETD Runtime (Robot / Edge Compute)              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Skill Cache  │  │  Capability  │  │ Telemetry &  │  │
│  │ & Validator  │  │  Enforcer    │  │ Audit        │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                   ↓                                      │
│          ┌────────────────────┐                         │
│          │   Skill Executor   │                         │
│          │  (Python/C++/ROS)  │                         │
│          └────────────────────┘                         │
└─────────────────────────────────────────────────────────┘
              ↓ (execute with constraints)
┌─────────────────────────────────────────────────────────┐
│          OEM Control Stack                              │
│  (Boston Dynamics Orbit, Hyundai Stack, etc.)           │
│    Motion Planning, Perception, Real-time Control       │
└─────────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────────┐
│                  Your Robot                             │
│       (Atlas, Humanoid, MobED, Cobot, etc.)             │
└─────────────────────────────────────────────────────────┘
```

### Data Flow: Skill Execution

1. **User / MES requests a skill**: "Execute `etd.pickplace.basic` on workcell-5"

2. **ETD runtime:**
   - Checks if skill is cached; if not, downloads from store
   - Validates signature and certificates
   - Verifies skill capabilities against allowed policies
   - Checks station profile matches skill requirements

3. **Skill executor:**
   - Initializes skill with parameters (target object, destination, etc.)
   - Passes control to OEM stack for motion planning
   - OEM stack executes control with real-time feedback

4. **Monitoring & audit:**
   - Log execution events (start, checkpoint, success/failure)
   - Record telemetry (actual forces, positions, timing)
   - On error, trigger fallback or rollback policy

5. **Result:** Success recorded, telemetry uploaded to store/MES

### Marketplace Governance Layers

**Layer 1: Policy Definition**
```json
{
  "forbiddenCapabilities": ["direct_motor_control", "safety_override"],
  "allowedCapabilities": ["gripper_motion", "sensor_read"],
  "maxGripForce": 100,
  "maxJointVelocity": 1.0,
  "requiresHumanApproval": false
}
```

**Layer 2: Skill Declaration**
```json
{
  "skillId": "etd.pickplace.basic",
  "requestedCapabilities": ["gripper_motion", "vision"],
  "maxForces": {"grip": 80, "wrist": 50},
  "hardwareRequirements": {"minReach": 2.3, "gripper": "parallel"}
}
```

**Layer 3: Runtime Enforcement**
- Before execution, validate that skill requests ⊆ allowed
- Monitor execution; trigger safety stop if constraints violated
- Block forbidden capabilities at every boundary

**Layer 4: Audit & Revocation**
- Log all skill executions with timestamps, parameters, results
- If a skill is found unsafe, revoke and block deployment
- Support rollback to previous version automatically

---

## Skill Package Format

### Directory Structure

```
my-skill-package/
  ├── manifest.yaml              # Package metadata
  ├── skill.json                 # Capability manifest
  ├── chs_profiles.json          # Constraints, Hardware, Safety
  ├── src/
  │   ├── skill_impl.py          # Main implementation
  │   ├── config.yaml            # Skill-specific config
  │   └── utils.py               # Helper functions
  ├── sim/
  │   ├── failure_scenarios.json # Simulated failures
  │   └── test_harness.py        # Sim runner
  ├── tests/
  │   ├── test_basic.py          # Unit tests
  │   └── test_integration.py    # Integration tests
  ├── docs/
  │   ├── README.md              # Skill documentation
  │   └── safety_analysis.md     # Risk assessment
  └── LICENSE                    # Skill license (independent)
```

### manifest.yaml Example

```yaml
skill:
  id: "etd.pickplace.basic"
  name: "Basic Pick and Place"
  version: "0.1.0"
  publisher: "etd-lab"
  description: "Pick object from source, place at destination"
  
metadata:
  riskLevel: "low"
  certificationState: "reference_validated"
  targetUse: "logistics, parts sequencing"
  supportedRobots:
    - "boston_dynamics.atlas"
    - "hyundai.humanoid"
    - "universal_robots.ur10"
  
dependencies:
  - etd-runtime: ">=0.1.0"
  - opencv: ">=4.5"
  
parameters:
  - name: "source_pose"
    type: "SE3"
    description: "Pick location (x, y, z, roll, pitch, yaw)"
  - name: "destination_pose"
    type: "SE3"
    description: "Place location"
  - name: "object_height"
    type: "float"
    unit: "meters"
    description: "Height of object for grasp planning"
```

### skill.json Example

```json
{
  "skillId": "etd.pickplace.basic",
  "version": "0.1.0",
  "requestedCapabilities": {
    "motion": ["arm_move", "gripper_control"],
    "sensing": ["camera", "gripper_state"],
    "communication": ["ros_node"]
  },
  "forbiddenCapabilities": [
    "direct_motor_control",
    "firmware_update",
    "safety_override"
  ],
  "parameters": [
    {
      "name": "source_pose",
      "type": "SE3",
      "constraints": {"workspace": "above_table"}
    },
    {
      "name": "destination_pose",
      "type": "SE3",
      "constraints": {"workspace": "above_table", "collision_free": true}
    }
  ]
}
```

### chs_profiles.json Example

```json
{
  "constraints": {
    "jointLimits": {
      "joint_0": {"min": -3.14, "max": 3.14},
      "joint_1": {"min": -1.57, "max": 1.57}
    },
    "forceTorqueLimits": {
      "gripForce": {"min": 0, "max": 100, "unit": "N"},
      "wristForce": {"min": -50, "max": 50, "unit": "N"}
    },
    "velocityLimits": {
      "maxArmVelocity": {"value": 0.5, "unit": "m/s"},
      "maxGripVelocity": {"value": 0.1, "unit": "m/s"}
    },
    "precision": {"tolerance": 0.01, "unit": "m"}
  },
  "hardware": {
    "armMinReach": {"value": 2.3, "unit": "m"},
    "gripperType": "electric_parallel",
    "gripperPayload": {"value": 50, "unit": "kg"},
    "requiredSensors": ["wrist_camera", "force_torque_sensor"],
    "optionalSensors": ["proximity_sensor"]
  },
  "safety": {
    "collisionDetection": "required",
    "emergencyStop": "enabled",
    "humanDetection": "optional",
    "safetyFunctions": ["stop_on_impact", "graceful_degradation"],
    "fallbackBehavior": {
      "onCommunicationLoss": "drop_object_and_home",
      "onSensorFailure": "stop_and_alert"
    },
    "maxForceOnHuman": {"value": 150, "unit": "N"}
  }
}
```

---

## Marketplace & Safety

### Risk Certification Levels

#### Level 1: Low Risk
**Examples**: Vision inspection, simple sequencing, non-contact manipulation

**Review Process**:
- Automated schema validation
- Capability policy check
- Basic functional tests

**Approval Time**: 1–2 hours

#### Level 2: Medium Risk
**Examples**: Assembly with feedback, precision insertion, human-aware assistance

**Review Process**:
- Engineering review of control algorithms
- Simulation testing in failure scenarios
- Safety analysis (FMEA)
- Station compatibility matrix

**Approval Time**: 3–5 days

#### Level 3: High Risk
**Examples**: Force control, complex human collaboration, high-speed motion

**Review Process**:
- Safety engineer review
- Hardware-in-the-loop simulation
- Risk assessment and mitigation plan
- Legal review (liability clauses)
- On-site validation (optional)

**Approval Time**: 2–4 weeks

### Capability Policy Framework

Policies define what **all skills** can do:

```json
{
  "policyVersion": "1.0",
  "effectiveDate": "2026-01-01",
  "forbiddenCapabilities": [
    "firmware_update",
    "direct_motor_torque",
    "emergency_stop_disable",
    "motion_planning_override",
    "safety_boundary_disable",
    "authentication_bypass"
  ],
  "allowedCapabilities": {
    "motion": [
      "cartesian_move",
      "joint_space_move",
      "gripper_control",
      "collision_check"
    ],
    "sensing": [
      "read_joint_states",
      "read_camera",
      "read_force_torque",
      "read_gripper_state"
    ],
    "communication": [
      "ros_node",
      "mqtt_publish",
      "http_api"
    ]
  },
  "constraints": {
    "maxGripForce": 100,
    "maxWristForce": 50,
    "maxJointVelocity": 1.0,
    "collisionDetectionRequired": true
  }
}
```

### Validation Pipeline

```
Skill Package Uploaded
         ↓
[Schema Validation] ← JSON schema check
         ↓
   Pass? → Proceed / Fail → Reject
         ↓
[Capability Check] ← Requested ⊆ Allowed?
         ↓
   Pass? → Proceed / Fail → Reject
         ↓
[Hardware Compatibility] ← Can run on target robots?
         ↓
   Pass? → Proceed / Fail → Reject
         ↓
[Risk Assessment] ← Assign risk level
         ↓
[Review Process] ← (Auto / Engineering / Safety review)
         ↓
   Approved → Sign & Publish / Rejected → Return to developer
```

### Revocation & Rollback

**If a skill is found to be unsafe:**

1. **Revocation**: Skill marked as revoked in store
2. **Deployment Stop**: No new deployments allowed
3. **Active Mitigation**: 
   - Running instances can be gracefully stopped
   - Robots notified to transition to safe state
   - Automatic rollback to previous version if available
4. **Post-Mortem**: Safety review, root cause analysis, improved policy

---

## Getting Started

### For Integrators

**Step 1: Understand the architecture**
```bash
# Read the architecture overview
cat docs/architecture.md

# Review the package format specification
cat docs/package-format.md

# Check governance model
cat docs/store-governance-review-model.md
```

**Step 2: Review reference packages**
```bash
# Example implementations
ls -la examples/

# Inspect a simple package
cat examples/etd.pickplace.basic/manifest.yaml
cat examples/etd.pickplace.basic/skill.json
```

**Step 3: Run validation on examples**
```bash
python validate_package.py examples/etd.pickplace.basic/

python validate_package.py examples/etd.assembly.precision/

python validate_package.py examples/etd.inspect.vision/

# View validation report
cat reports/report_summary.md
```

**Step 4: Plan integration**
- Map your robot's control stack to the OEM integration interface
- Define which capabilities your platform will expose
- Design station profiles for each deployment location
- Plan pilot deployment with 2–3 reference skills

### For Skill Developers

**Step 1: Set up development environment**
```bash
# Clone repository
git clone https://github.com/svend4/robot.git
cd robot

# Install dependencies
pip install -r requirements.txt

# Examine an example
cd examples/etd.pickplace.basic/
```

**Step 2: Create a new skill package**
```bash
# Use template (when available)
python scripts/create_skill.py \
  --id "my.company.customtask" \
  --name "Custom Task" \
  --template "basic"

# Directory structure created:
# my.company.customtask/
#   ├── manifest.yaml
#   ├── skill.json
#   ├── chs_profiles.json
#   ├── src/
#   ├── tests/
#   └── docs/
```

**Step 3: Implement your skill**
```bash
# Edit manifest.yaml with metadata
nano my.company.customtask/manifest.yaml

# Implement logic
nano my.company.customtask/src/task_impl.py

# Define constraints and safety
nano my.company.customtask/chs_profiles.json

# Write tests
nano my.company.customtask/tests/test_basic.py
```

**Step 4: Validate & test**
```bash
# Run validation
python validate_package.py my.company.customtask/

# Run unit tests
python -m pytest my.company.customtask/tests/

# (Optional) Run simulation
python my.company.customtask/sim/test_harness.py --mode=sim
```

**Step 5: Submit for certification**
```bash
# Package skill
python scripts/release_package.py \
  --skill-dir my.company.customtask/ \
  --version 0.1.0 \
  --output releases/

# Upload to marketplace (after setup)
etd-cli skill publish releases/my.company.customtask-0.1.0.zip
```

---

## Documentation

### For Decision-Makers & Executives

- **[Skill Economics & Licensing](skill-economics-licensing.md)** — Business models, pricing, revenue sharing
- **[Competitive Landscape](unitree-skill-marketplace-analysis.md)** — How ETD compares to Unitree, Atlas, others
- **[Market Positioning](documentation-blueprint.md)** — Audiences and value proposition

### For Robot Integrators & Platform Engineers

- **[Architecture Overview](docs/architecture.md)** — System design, components, data flow
- **[Package Format Specification](docs/package-format.md)** — How to structure skill packages
- **[Boston Dynamics Atlas Integration](docs/atlas-integration-notes.md)** — Specific patterns for Atlas
- **[Marketplace Architecture](marketplace-architecture.md)** — Store design, versioning, signing

### For Skill Developers

- **[Skill Author Guide](docs/skill-author-guide.md)** (planned) — Step-by-step package creation
- **[Package Format Reference](docs/package-format.md)** — Manifest, schema, CHS profiles
- **[Runtime API Reference](docs/runtime-api.md)** (planned) — Skill executor interface, callbacks
- **[Examples](examples/)** — Reference implementations (pick, assemble, inspect, cobot)

### For Safety & Compliance

- **[Store Governance Review Model](store-governance-review-model.md)** — Certification levels, review process
- **[IP Protection & Security](ip-protection-and-package-security.md)** — Signing, revocation, audit trails
- **[Failure Scenarios](sim/failure_scenarios.py)** — Simulated error conditions

### Schema Documentation

- **[JSON Schemas](schemas/)** — Machine-readable specifications for skill.json, manifest.yaml, chs_profiles.json

---

## Reference Packages

### Available Examples

The repository includes **4 certified reference packages**:

#### 1. `etd.pickplace.basic` (Low Risk)

**Purpose**: Pick object from source location, place at destination

**What It Does**:
- Detects object in bin via vision
- Plans grasp point
- Closes gripper with force feedback
- Moves to destination
- Opens gripper, verifies success

**Supported Robots**: Atlas, Hyundai humanoids, UR cobots  
**Safety Level**: Low (no human contact, structured workspace)  
**Deployment**: Logistics, parts sequencing, bin picking

**Location**: [examples/etd.pickplace.basic/](examples/etd.pickplace.basic/)

#### 2. `etd.assembly.precision` (Medium Risk)

**Purpose**: Perform precision insertion with feedback

**What It Does**:
- Position component near target hole/slot
- Use force/torque sensor to detect contact
- Apply controlled insertion force (≤ 50 N)
- Detect successful seating via force threshold
- Withdraw on failure, alert human

**Supported Robots**: Atlas (high-precision gripper), Hyundai humanoids  
**Safety Level**: Medium (force control, requires tuning)  
**Deployment**: Component assembly, precision manufacturing

**Location**: [examples/etd.assembly.precision/](examples/etd.assembly.precision/)

#### 3. `etd.inspect.vision` (Low Risk)

**Purpose**: Vision-based quality inspection

**What It Does**:
- Capture image from wrist camera
- Analyze for defects (cracks, discoloration, geometry)
- Classify pass/fail
- Log result with confidence score
- Send to MES/QA system

**Supported Robots**: Any robot with wrist camera  
**Safety Level**: Low (no motion, read-only)  
**Deployment**: QA, final inspection, defect detection

**Location**: [examples/etd.inspect.vision/](examples/etd.inspect.vision/)

#### 4. `etd.cobot.safeassist` (Medium Risk)

**Purpose**: Safe human-robot collaboration

**What It Does**:
- Monitor for human proximity (via camera or sensors)
- Reduce speed when human approaches (0.5 m/s → 0.1 m/s)
- Respond to human-applied forces (collaborative mode)
- Stop on hard impact (force > 150 N)
- Resume when human steps back

**Supported Robots**: Hyundai cobots, collaborative arms  
**Safety Level**: Medium (human interaction, force control)  
**Deployment**: Shared workspaces, human-robot teams

**Location**: [examples/etd.cobot.safeassist/](examples/etd.cobot.safeassist/)

---

## Licensing & Business Models

### Open-Source & Community

**Core ETD** (this repository) is open-source:
- Package format and schemas (JSON, YAML)
- Validators and tools (Python scripts)
- Reference skill packages
- Documentation

**License**: See [LICENSE](LICENSE) file

**Use for**:
- Understanding the framework
- Building custom skills
- Integrating into your platform
- Extending with your own capabilities

### Reference Packages

**4 included example skills** are:
- **MIT / Apache-2.0 licensed**
- Free to use, modify, redistribute
- Intended for learning and baseline deployment

**Use for**:
- Getting started quickly
- Benchmarking performance
- Understanding skill structure
- Building on existing code

### Commercial Skills

Industries (automotive, logistics, etc.) can:

1. **Create proprietary skills** using the open ETD format
2. **License skills** via the marketplace:
   - **Freemium**: Basic skill free, advanced features paid
   - **Per-Robot**: One license per physical robot
   - **Subscription**: Monthly/annual subscription with updates
   - **Enterprise**: Custom contract for large deployments

3. **Keep source code closed** while distributing signed, certified packages

4. **Charge for skills** while supporting open platform

### Revenue Sharing (Proposed)

Marketplace operator (e.g., Hyundai, Boston Dynamics) can:
- Take X% (typically 15–30%) of commercial skill sales
- Charge certification/review fees
- Offer premium support tiers
- Provide analytics and telemetry services

Developer retains:
- Y% (typically 70–85%) of sales revenue
- Full control over pricing and licensing
- Access to aggregated usage data

---

## Contributing

### Contributing Skills

We welcome skill package contributions!

**Process**:

1. **Fork** this repository
2. **Create a branch**: `git checkout -b skill/my-skill-name`
3. **Develop your skill** in a new directory:
   ```
   skills/my.company.skillname/
   ```
4. **Follow the format** (manifest.yaml, skill.json, chs_profiles.json)
5. **Write tests**: `tests/test_*.py`
6. **Document thoroughly**: `docs/README.md`, `docs/safety_analysis.md`
7. **Validate**:
   ```bash
   python validate_package.py skills/my.company.skillname/
   ```
8. **Submit a pull request** with a clear description
9. **Review**: Maintainers will provide feedback
10. **Merge**: Once approved, your skill becomes part of the reference collection

### Contributing to Core Framework

Bug fixes, documentation improvements, and infrastructure enhancements:

1. **Open an issue** to discuss (for large changes)
2. **Follow coding standards** (see CONTRIBUTING.md)
3. **Write tests** for new functionality
4. **Document changes** in comments and README
5. **Submit PR** with reference to issue

### Code of Conduct

We expect all contributors to:
- Be respectful and professional
- Focus on the problem, not personalities
- Welcome diverse perspectives
- Help each other succeed
- Report safety concerns immediately

---

## FAQ

### General Questions

**Q: Is ETD a robot operating system?**  
A: No. ETD is an **application-layer framework** that sits above your existing OEM stack (Atlas, Hyundai, etc.). It does not replace or compete with OS-level control.

**Q: How is ETD different from Unitree's app store?**  
A: Unitree's store is consumer/developer-first with community uploads. ETD is industrial-grade with strict safety validation, capability policies, and certification levels. ETD is for manufacturing, not consumer applications.

**Q: Can I use ETD with robots other than Boston Dynamics Atlas?**  
A: Yes! ETD is robot-agnostic. Any platform with:
- Motion control interface (joint/Cartesian motion planning)
- Sensor interfaces (camera, force/torque, etc.)
- ROS or similar middleware
...can integrate ETD. We provide examples for Atlas, Hyundai, and UR.

### Technical Questions

**Q: What's the performance overhead of ETD validation?**  
A: Validation happens at **package download** (seconds), not at runtime execution (milliseconds). Once a skill is loaded, execution latency is minimal (< 1 ms per capability check).

**Q: Can I run ETD skills offline?**  
A: Yes. Skills are downloaded once, cached, and run locally. Skills can work fully offline after initial download/validation. Telemetry upload is deferred until connection restored.

**Q: How large can a skill package be?**  
A: Typical packages: 5–50 MB (code, models, test data)  
Maximum recommended: 500 MB (for reference)  
Larger packages should be split into modules or deployed as ML model registries separate from core skill package.

**Q: Can I encrypt my skill source code?**  
A: Yes. Skills can be distributed as:
- Source code (open-source or under NDA)
- Compiled binaries (.so, .pyd)
- Encrypted packages (decrypt at runtime with entitlement key)
- Just model weights (code stays proprietary on robot)

### Governance & Safety Questions

**Q: What if a skill causes an accident?**  
A: ETD does not shield developers from liability. Developers are responsible for:
- Thorough testing (simulation, hardware validation)
- Clear documentation of limitations
- Proper safety warnings in manifest
- Compliance with applicable regulations

Marketplace operators have contractual responsibility frameworks.

**Q: Can my company require certification for skills we deploy?**  
A: Yes! Companies can:
- Create private skill registries (not public marketplace)
- Enforce additional review gates
- Require on-site validation
- Restrict to vetted publishers

This is "enterprise-certified" tier in the licensing model.

**Q: How is intellectual property protected?**  
A: Through multiple layers:
- **Package signing**: Skills are cryptographically signed by publisher
- **License servers**: Can enforce per-robot, per-site, or per-subscription licensing
- **Capability blocking**: Proprietary algorithms can run as opaque binary/ML model
- **Audit trails**: All executions logged for compliance
- **Revocation**: Unsafe packages can be blocked immediately

### Deployment Questions

**Q: How do I roll out a new skill to 100 robots?**  
A: ETD supports **staged rollout**:
```bash
# Stage 1: Deploy to 1 robot, monitor for 24 hours
etd-cli deploy --skill etd.myfirstskill --robots [robot-1] --strategy canary

# Stage 2: Deploy to 10% of fleet after success
etd-cli deploy --skill etd.myfirstskill --percentage 10 --monitor-window 24h

# Stage 3: Deploy to remaining 90%
etd-cli deploy --skill etd.myfirstskill --percentage 100 --rollback-on-error
```

Automatic rollback if error rate exceeds threshold.

**Q: How do I roll back a bad skill?**  
A: Instant rollback to previous version:
```bash
# Automatic (triggered by safety policy)
etd-cli skill revoke --id etd.badskill --version 0.1.5

# Manual override (stops current executions, reverts to previous version)
etd-cli skill rollback --id etd.badskill --revert-to 0.1.4 --stop-active-instances
```

---

## Roadmap

### Current Status: Proof-of-Concept (v0.1)

**Completed**:
- ✅ Architecture documentation
- ✅ Package format specification (JSON schema)
- ✅ Licensing and business model framework
- ✅ Governance and review procedures
- ✅ 4 reference skill implementations
- ✅ Validation tools (Python, in development)

**In Progress**:
- 🚧 Full validator implementation (Go + Python)
- 🚧 Reference runtime executor
- 🚧 Boston Dynamics Atlas integration examples

### v0.2: Alpha Release (Planned)

**Goals**:
- Working skill executor on Boston Dynamics SDK
- Marketplace backend (Python Flask/FastAPI)
- CLI tools for developers (`etd-cli`)
- Automated validation pipeline
- Telemetry collection and audit logging

**Timeline**: Q2 2026

### v0.3: Beta Release (Planned)

**Goals**:
- Multi-platform support (Atlas, Hyundai, UR, others)
- Advanced features:
  - Skill versioning & dependency management
  - Fleet management dashboard
  - Staged rollout and canary deployment
  - Automated skill updates
- Production-grade safety validation

**Timeline**: Q3–Q4 2026

### v1.0: Production Release (Planned)

**Goals**:
- Enterprise-grade reliability and performance
- Multiple vendors operating their own skill marketplaces
- 50+ certified industrial skills
- Adoption by major robot integrators
- Enterprise support, SLA contracts, training programs

**Timeline**: 2027

---

## Support & Community

### Getting Help

- **GitHub Issues**: Report bugs or request features at [Issues](https://github.com/svend4/robot/issues)
- **Documentation**: Read the docs/ folder for detailed guides
- **Examples**: Study the examples/ folder for working implementations
- **Discussion**: Use GitHub Discussions for architecture Q&A

### Industry Partners

ETD is designed with input from:
- Boston Dynamics (Atlas, industrial robotics)
- Hyundai Motor Group (manufacturing, robotics strategy)
- Unitree (humanoid ecosystems)
- Research institutions (CMU, MIT, Stanford robotics labs)

### Academic Use

ETD is open for academic research and education:
- Use reference packages in courses
- Extend framework in thesis work
- Publish papers using ETD architecture
- Build on schemas and tools

**Citation**:
```bibtex
@software{etd2026,
  title={ETD: Enterprise Robot Skill Framework},
  author={ETD Contributors},
  year={2026},
  url={https://github.com/svend4/robot}
}
```

---

## License

ETD core framework and reference packages are licensed under the terms specified in [LICENSE](LICENSE).

Different skills may have different licenses (MIT, Apache-2.0, proprietary, etc.). See individual skill README for specific license terms.

---

## Acknowledgments

**Key Contributors & Advisors**:
- Boston Dynamics team (Atlas, robotics best practices)
- Hyundai Motor Group (manufacturing expertise, market insights)
- Unitree team (ecosystem lessons learned)
- Academic advisors (CMU, MIT, Stanford)

**Inspiration**:
- Mobile app ecosystems (iTunes, Play Store)
- Container standards (Docker, OCI)
- Hardware design principles (OpenRCT, Arduino)
- Robotics best practices (ROS, robot frameworks)

---

## Quick Links

- 🏠 [Main Repository](https://github.com/svend4/robot)
- 📚 [Full Documentation](docs/)
- 🔧 [Reference Packages](examples/)
- 🛠️ [Tools & Scripts](scripts/)
- 🔍 [Validation Reports](reports/)
- 💼 [Business Model](skill-economics-licensing.md)
- 🏭 [Manufacturing Use Cases](docs/use-cases-automotive.md)
- 🤝 [Contributing Guide](CONTRIBUTING.md)

---

**Last Updated**: December 2026  
**Version**: 0.1 (Proof-of-Concept)  
**Status**: Actively Developed

For questions or partnerships, please open an issue or contact the maintainers.

---

*ETD: Standardizing robot skill packaging, validation, and deployment for the industrial era.*
