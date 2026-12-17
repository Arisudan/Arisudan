<p align="center">
  <img src="./assets/header.svg" alt="ARISUDAN TH. | Embedded Systems · Robotics · Autonomous AI" width="100%" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=900&color=FFC857&background=0D1117&center=true&vCenter=true&width=820&height=60&lines=Software+Engineer+Intern+%40+HTIC%2C+IIT+Madras;Drones+that+see%2C+navigate+and+decide;PX4+%C2%B7+ROS+2+%C2%B7+Jetson+Orin+NX+%C2%B7+Visual+SLAM;GPS-denied+autonomy+%C2%B7+Edge+AI+%C2%B7+Embedded" alt="Typing animation" />
</p>

<img src="https://i.pinimg.com/originals/42/b4/22/42b4229a9ec3145edaa895b2415dd720.gif" alt="Banner" width="100%" />

<p align="center">
  <img src="https://img.shields.io/badge/STATUS-OPEN_TO_WORK-00E676?style=for-the-badge&labelColor=0D1117" />
  <img src="https://komarev.com/ghpvc/?username=Arisudan&label=PROFILE%20VIEWS&color=FFC857&style=for-the-badge&labelColor=0D1117" />
  <img src="https://img.shields.io/github/followers/Arisudan?label=FOLLOWERS&style=for-the-badge&color=8A2BE2&labelColor=0D1117" />
</p>

<p align="center">
  <a href="#hire-me"><img src="https://img.shields.io/badge/HIRE_ME-0D1117?style=for-the-badge&logo=gmail&logoColor=EA4335" /></a>
  <a href="#about"><img src="https://img.shields.io/badge/ABOUT-0D1117?style=for-the-badge&logo=readme&logoColor=FFC857" /></a>
  <a href="#projects"><img src="https://img.shields.io/badge/PROJECTS-0D1117?style=for-the-badge&logo=github&logoColor=8A2BE2" /></a>
  <a href="#tech-stack"><img src="https://img.shields.io/badge/STACK-0D1117?style=for-the-badge&logo=nvidia&logoColor=76B900" /></a>
  <a href="#journey"><img src="https://img.shields.io/badge/JOURNEY-0D1117?style=for-the-badge&logo=target&logoColor=FF6F00" /></a>
  <a href="#github-analytics"><img src="https://img.shields.io/badge/ANALYTICS-0D1117?style=for-the-badge&logo=blender&logoColor=F5792A" /></a>
  <a href="#contact"><img src="https://img.shields.io/badge/CONTACT-0D1117?style=for-the-badge&logo=linkedin&logoColor=0A66C2" /></a>
</p>

<h2 id="hire-me">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/hire-me-dark.svg">
    <img src="./assets/headings/hire-me-light.svg" alt="Hire me" width="100%" />
  </picture>
</h2>

| | |
|:--|:--|
| **Looking for** | Robotics, autonomy, embedded and edge-AI roles |
| **Focus** | UAV autonomy · Visual SLAM · Perception on Jetson |
| **Now** | Software Engineer Intern, HTIC, IIT Madras Research Park |
| **Education** | M.E. Embedded & Real-Time Systems, PSG College of Technology |
| **Recognition** | IEEE EU-REKA 2023 Finalist |
| **Shipped** | [SweepSAR](https://github.com/Arisudan/sweepsar): open-source search-and-rescue survey planner, on PyPI · DroneLite: camera-guided indoor drone with custom Betaflight firmware and a PyQt6 ground station |
| **Portfolio** | [arisudan.github.io/portfolio](https://arisudan.github.io/portfolio/) |
| **Contact** | [arisudant@gmail.com](mailto:arisudant@gmail.com) · [LinkedIn](https://linkedin.com/in/arisudanth) |

<p align="center">
  <a href="mailto:arisudant@gmail.com"><img src="https://img.shields.io/badge/EMAIL-ME-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://linkedin.com/in/arisudanth"><img src="https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://arisudan.github.io/portfolio/"><img src="https://img.shields.io/badge/PORTFOLIO-VISIT-FFC857?style=for-the-badge&logo=githubpages&logoColor=0D1117&labelColor=0D1117" alt="Portfolio" /></a>
</p>

<h2 id="about">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/about-dark.svg">
    <img src="./assets/headings/about-light.svg" alt="About" width="100%" />
  </picture>
</h2>

I build **systems that sense, understand and act**: autonomous UAVs, Visual SLAM pipelines and edge-AI perception on NVIDIA Jetson.

Most of my work sits where hardware meets software: flight firmware and radio links, ground-station tools, and perception that runs on small onboard computers. I also build open-source software for public-benefit problems, such as offline search-and-rescue survey planning.

| Area | What I do | Where to see it |
|:--|:--|:--|
| **UAV autonomy** | GPS-denied indoor flight, camera-guided navigation, obstacle avoidance from depth | [Drone 1.5](https://github.com/Arisudan/Drone-1.5) · DroneLite (private) |
| **Perception and SLAM** | Visual and visual-inertial SLAM, detection, optical flow | [ORB-SLAM3 D435i](https://github.com/Arisudan/ORB_SLAM3_D435i_ROS2_Jazzy_Setup) · [Lane Detection](https://github.com/Arisudan/Lane-Detection-YOLO-V8) |
| **Flight software** | Betaflight firmware builds, ELRS link, PyQt6 ground station, blackbox log analysis | DroneLite (private) · [droneforge-toolkit](https://github.com/Arisudan/droneforge-toolkit) |
| **Open source** | Offline search-and-rescue survey planning, published on PyPI | [SweepSAR](https://github.com/Arisudan/sweepsar) |

```mermaid
flowchart LR
  S[Sense<br/>RealSense · LiDAR · IMU] --> P[Perceive<br/>SLAM · YOLO · Depth]
  P --> D[Decide<br/>Mapping · Path Planning]
  D --> A[Act<br/>PX4 · MAVLink · Motors]
  A -.->|feedback| S
```

<h2 id="projects">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/projects-dark.svg">
    <img src="./assets/headings/projects-light.svg" alt="Projects" width="100%" />
  </picture>
</h2>

### Featured

| Project | What it does | Stack | Status |
|:--|:--|:--|:--|
| **[SweepSAR](https://github.com/Arisudan/sweepsar)** | Plans search-and-rescue drone surveys offline: lawn-mower coverage, battery-aware sorties, keep-out zones, QGroundControl export. Planning only, it never controls a vehicle. | Python (no dependencies), Tkinter | Public · on PyPI · open to contributors |
| **DroneLite** | Camera-based autonomous flight for small indoor drones. Click a point on the video to fly there, map a room, avoid obstacles from depth, follow a person. | Custom Betaflight firmware, ELRS, PyQt6 GCS, Gazebo | Private repository |
| **[Drone 1.5](https://github.com/Arisudan/Drone-1.5)** | GPS-denied autonomous indoor quadrotor. | PX4, Jetson Orin NX, RealSense D435i, LiDAR, Gazebo | Public |
| **[droneforge-toolkit](https://github.com/Arisudan/droneforge-toolkit)** | Dependency-free analysis tools for Betaflight blackbox log CSVs. | Python | Public |

### Perception and SLAM

| Project | What it does | Stack |
|:--|:--|:--|
| **[ORB-SLAM3 D435i](https://github.com/Arisudan/ORB_SLAM3_D435i_ROS2_Jazzy_Setup)** | Visual and visual-inertial SLAM on ROS 2 Jazzy. | ORB-SLAM3, RealSense, ROS 2 |
| **[Lane Detection](https://github.com/Arisudan/Lane-Detection-YOLO-V8)** | Lane and object detection for ADAS. | YOLOv8, OpenCV, Hough |
| **[Optical Flow](https://github.com/Arisudan/Optical-Flow-using-Lucas-Kanade)** | Lucas-Kanade motion estimation. | OpenCV, Python |

### Ground control, FPV and applications

| Project | What it does | Stack |
|:--|:--|:--|
| **[Walle GCS](https://github.com/Arisudan/Walle_GCS)** | UAV ground control and mission monitoring. | UAV, Telemetry |
| **[Walle FPV](https://github.com/Arisudan/Walle_FPV)** | FPV UAV with companion-computer integration. | UAV, Embedded computing |
| **[ASTER](https://github.com/Arisudan/AI-Enhanced-Infotainment-System)** | AI infotainment with voice assistant and emotion recognition. | Python, AI, Computer vision |

<h2 id="tech-stack">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/tech-stack-dark.svg">
    <img src="./assets/headings/tech-stack-light.svg" alt="Tech stack" width="100%" />
  </picture>
</h2>

<p align="center">
  <img src="./assets/stack-marquee.svg" alt="Scrolling list of tools" width="100%" />
</p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=c,cpp,py,bash,linux,ubuntu,docker,git,github,vscode,pytorch,tensorflow,opencv,arduino,matlab,cmake&perline=8&theme=dark" />
</p>

<h2 id="journey">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/journey-dark.svg">
    <img src="./assets/headings/journey-light.svg" alt="Journey" width="100%" />
  </picture>
</h2>

| Stage | Role | Where |
|:--|:--|:--|
| **Now** | Software Engineer Intern | HTIC, IIT Madras Research Park · Chennai |
| **Industry** | Automotive Intern (3 months) | Jayem Automotives Pvt. Ltd. · Coimbatore |
| **Postgraduate** | M.E. Embedded & Real-Time Systems | PSG College of Technology · Coimbatore |
| **Undergraduate** | B.E. Electrical & Electronics Engineering | St. Joseph's College of Engineering |

**Leadership and recognition**

- IEEE EU-REKA 2023: Finalist
- Former Vice Chairperson, IEEE SJCE Student Branch
- Former Chairperson, IEEE SIGHT SJCE
- Volunteer, IEEE Madras Section
- Global Marketing Designer, IEEE Young Professionals

<h2 id="github-analytics">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/github-analytics-dark.svg">
    <img src="./assets/headings/github-analytics-light.svg" alt="GitHub analytics" width="100%" />
  </picture>
</h2>

<p align="center">
  <img src="./profile-summary-card-output/tokyonight/3-stats.svg" alt="GitHub stats" width="49%" />
  <img src="./profile-summary-card-output/tokyonight/2-most-commit-language.svg" alt="Most used languages by commits" width="49%" />
</p>

<h2 id="beyond-engineering">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/beyond-engineering-dark.svg">
    <img src="./assets/headings/beyond-engineering-light.svg" alt="Beyond engineering" width="100%" />
  </picture>
</h2>

Singing · Sketching · Athletics · Public speaking · Learning

<h2 id="contact">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/headings/contact-dark.svg">
    <img src="./assets/headings/contact-light.svg" alt="Contact" width="100%" />
  </picture>
</h2>

<p align="center"><b>Hiring for robotics, autonomy, embedded or edge-AI roles? Let's talk.</b></p>

<p align="center">
  <a href="mailto:arisudant@gmail.com"><img src="https://img.shields.io/badge/HIRE_ME-EMAIL-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
  <a href="https://linkedin.com/in/arisudanth"><img src="https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://github.com/Arisudan"><img src="https://img.shields.io/badge/GITHUB-FOLLOW-181717?style=for-the-badge&logo=github&logoColor=white" /></a>
</p>
