# KryptoSpy

**Mobile Robotics & Embedded Control System**

**Md. Musfique Billah (Musfique B. Mahin)** — Project initiator, primary author and lead technical developer  
BRAC University · CSE461: Introduction to Robotics · January 2025

![Original KryptoSpy prototype](media/prototype.jpg)

## Project summary

I started KryptoSpy to explore how a small mobile robot could be controlled remotely and observe its surroundings in small spaces. My idea was to combine smartphone control, embedded programming, mechanical actuation and sensors into a low-cost physical prototype instead of using a traditional controller.

I led the technical implementation within **two days**, and the project received **Full marks** and positive faculty feedback for its new idea and practical demonstration (based on my academic evaluation and recollection).

## Operational demonstration

![Animated excerpt from the original KryptoSpy operational demonstration](media/demo-preview.gif)

[Watch the 15-second MP4 excerpt](media/demo-preview.mp4). The animation and video are taken from the original 2025 footage. They are cropped and muted for public viewing. The full original recording is kept private until privacy and sharing concerns are reviewed.

The prototype showed smartphone control, four-wheel movement, a servo-operated mechanical shield and ultrasonic distance measurements at different angles. I remember using React Native and Flask, but the original frontend, backend and sensor scripts are no longer available.

## My contribution

- Came up with the idea and led the technical implementation and final demonstration.
- Researched, selected, sourced and purchased components based on compatibility, availability and budget.
- Used Python and Raspberry Pi GPIO for embedded control and connected the React Native smartphone interface to a Flask backend over Wi-Fi.
- Connected and tested motors, servo actuation and ultrasonic distance sensing. Worked on hardware, software and power-related issues.
- Helped with system planning, component budgeting, risk assessment and technical documentation.

## System architecture

The smartphone used a separately hosted React Native interface. It sent control requests to the Flask backend over Wi-Fi. Python used the Raspberry Pi 3 GPIO pins to control the connected hardware and test sensor readings.

![KryptoSpy layered system architecture](media/system-architecture.png)

*This diagram is based on the original system. The dashed application nodes show software or hosting details that could not be recovered. The dashed DHT11 connection shows that its operation could not be verified. The exact API routes, payloads, hosting devices, network configuration and wiring details are not available. I remember using Raspberry Pi OS, but this could not be independently verified.*

<details>
<summary><strong>Runtime workflow — from smartphone command to motor actuation</strong></summary>

![KryptoSpy runtime sequence diagram](media/runtime-workflow.png)

The recovered CLI motor script uses timed movement and sets all motor control pins to LOW to stop. The exact timing and stop mechanism of the original remote control system are unknown. The sequence diagram shows the general workflow, not the original API specification.

</details>

## Technical specifications

| Component | Specification / role |
|---|---|
| Microcomputer | Raspberry Pi 3 |
| Operating system | Raspberry Pi OS (recalled; version unknown) |
| Mobile interface | React Native, separately hosted |
| Backend | Flask / Python |
| Communication | Wi-Fi |
| Hardware interface | RPi.GPIO (BCM pin numbering) |
| Locomotion | 4WD chassis, DC motors and motor driver (model unknown) |
| Mechanical actuation | Servo motors; mechanical shield; Made the demo with Popsicles |
| Distance sensing | Ultrasonic sensor; angular distance experiments |
| Environmental sensing | DHT11 hardware; operation unverified |
| Prototyping components | Breadboards, jumper wires, resistors, power and cooling components |

I selected components based on the system requirements and kept the prototype affordable. The original presentation includes the full component and cost list. The total written in the presentation is BDT 4,142, but the listed costs add up to BDT 4,222. Neither amount is confirmed as the actual cost. The presentation also mentions Pi 4 in the risk discussion, but I used Pi 3 for the prototype.

## Source code & validation

This is a **partial recovery of the original academic project**, not a complete working copy of the remotely controlled rover.

| File | Purpose |
|---|---|
| [Original motor-control script (2025)](archive/motor_control_2025.txt) | Original recovered code, kept unchanged |
| [Refined motor controller (2026)](src/motor_control.py) | Separate code refactor with AI assistance to make the code easier to read and reuse |
| [Software tests](tests/test_motor_control.py) | Unit tests using simulated GPIO without physical hardware |
| [Dependencies](requirements.txt) | RPi.GPIO; original version unknown |

The refactor keeps the movement patterns and stop logic in one place. It keeps the original BCM pins, forward/left/right movement patterns and timing. It also separates the entry point, improves cleanup and adds mock-based tests. Reverse movement is disabled because both the original reverse and stop patterns set all outputs to LOW. No new wiring or reverse pattern was added.

Run the four hardware-free unit tests from the repository root using Python 3:

```sh
python -m unittest discover -s tests
```

The motor controller needs a compatible Raspberry Pi environment and RPi.GPIO. **Physical operation and electrical safety have not been validated.** The original motor driver model, ratings, power setup and wiring details are missing. Do not power the motors using only this archive. The tests check software calls, not physical movement direction or braking.

## Limitations & future development

We had only two days to develop the prototype. This limited our work on the environmental monitoring dashboard, live video and audio streaming, and environmental mapping. Full autonomous navigation is also not verified. These were planned features, not completed features.

The original React Native, Flask and sensor source files are no longer available. This makes it difficult to recreate the complete system. The original demonstration and documents show evidence of the prototype we built. The 2026 motor-controller refactor does not replace or recreate the missing components.

## Original project documentation

| Evidence | Contents |
|---|---|
| [Academic presentation (PDF)](docs/project-presentation.pdf) | 14 slides: idea, objectives, hardware, budget, planned features and engineering challenges |
| [User manual (PDF)](docs/user-manual.pdf) | Five pages: product idea, planned operation and user interaction |
| [Operational demonstration (MP4)](media/demo-preview.mp4) | Short clip from the original video showing the prototype |

The PDFs include both planned and demonstrated features. Student identifier fields on the identified pages were hidden for public sharing. The original names and copyright notice are kept. The unchanged PDFs and full 66.6-second video are kept in the private evidence archive. Permission to share the full video and audio, and permission from the project members, are still pending.

## Acknowledgments

KryptoSpy was a five-member undergraduate team project. I started the project and led the technical development. I would like to thank my teammates for their support with construction, preparation and documentation:

- Hridita Barua
- S.M. Sihat Islam
- Muaz Ibne Ashraf
- Zasia Farzin Siraz

I also thank the faculty for their guidance, evaluation and encouragement.

No open-source license has been added to this project. Reuse and distribution depend on the rights and permissions of the original contributors.
