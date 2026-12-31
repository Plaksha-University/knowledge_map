"""
Stage 0: Epistemic Framework & Ontology Schema (CKMF Layer 0)
Defines tracks, Revised Bloom's Taxonomy verb lexicons, SFIA/ABET skill domains,
CPC Career Role mappings, and structural audit rules used across extraction,
organization, matching, and visualization.
"""

TRACK_SCHEMA = {
    "FOUND": {"name": "Freshmore Foundation", "short": "Foundation", "color": "#475569"},
    "CSAI":  {"name": "Computer Science & AI", "short": "CS & AI", "color": "#4f46e5"},
    "DSEB":  {"name": "Data Sci, Econ & Business", "short": "DSEB", "color": "#0284c7"},
    "RCPS":  {"name": "Robotics & Cyber-Physical", "short": "RCPS", "color": "#ea580c"},
    "BSE":   {"name": "Biological Systems Eng", "short": "BSE", "color": "#059669"},
    "ETHUM": {"name": "Entrepreneurship & Humanities", "short": "ET & Hum", "color": "#db2777"},
}

BLOOM_LEXICON = {
    "L1-L2": {
        "label": "Remember & Understand",
        "verbs": ["define", "describe", "identify", "explain", "summarize", "classify", "illustrate", "interpret"]
    },
    "L3-L4": {
        "label": "Apply & Analyze",
        "verbs": ["apply", "implement", "compute", "solve", "analyze", "compare", "differentiate", "model", "examine"]
    },
    "L5-L6": {
        "label": "Evaluate & Create",
        "verbs": ["design", "architect", "synthesize", "formulate", "optimize", "critique", "evaluate", "construct", "deploy"]
    }
}

SKILL_TAXONOMY = [
    {"skill": "Python & Scientific Computing", "cat": "Technical & Programming", "keywords": ["python", "numpy", "scipy", "pandas", "matplotlib"]},
    {"skill": "C / C++, OOP & Data Structures", "cat": "Technical & Programming", "keywords": ["c++", "object-oriented", "trees", "graphs", "pointers", "stl"]},
    {"skill": "R, Stata & Econometric Computing", "cat": "Technical & Programming", "keywords": ["stata", "r programming", "ols", "panel data", "econometrics"]},
    {"skill": "PyTorch, Deep Learning & LLM Engineering", "cat": "AI & Machine Learning", "keywords": ["pytorch", "tensorflow", "transformer", "llm", "cnn", "neural network"]},
    {"skill": "CUDA, GPU Kernels & Systems Parallelism", "cat": "AI & Machine Learning", "keywords": ["cuda", "gpu", "parallel", "kernel", "pipelining", "multicore"]},
    {"skill": "Symbolic AI, Logic Programming (Prolog) & Graphs", "cat": "AI & Machine Learning", "keywords": ["prolog", "first-order logic", "ontology", "heuristic search", "graph"]},
    {"skill": "Reinforcement Learning, Bandits & Online Optimization", "cat": "AI & Machine Learning", "keywords": ["reinforcement learning", "mdp", "bandit", "regret", "policy gradient"]},
    {"skill": "Multivariable Calculus, ODEs & Vector Fields", "cat": "Quantitative & Analytical", "keywords": ["calculus", "ode", "partial derivative", "laplace", "fourier", "vector"]},
    {"skill": "Probability, Bayesian Inference & Stochastic Processes", "cat": "Quantitative & Analytical", "keywords": ["probability", "bayes", "markov", "stochastic", "mcmc", "gillespie"]},
    {"skill": "Micro/Macroeconomic, Game-Theoretic & Policy Modeling", "cat": "Quantitative & Analytical", "keywords": ["equilibrium", "nash", "oligopoly", "macroeconomics", "welfare", "auction"]},
    {"skill": "Embedded MCUs (Arduino/ESP32/STM32), RTOS & IoT", "cat": "Robotics & Cyber-Physical", "keywords": ["arduino", "esp32", "stm32", "rtos", "microcontroller", "embedded"]},
    {"skill": "ROS / Gazebo, SLAM, Kalman Filtering & Control", "cat": "Robotics & Cyber-Physical", "keywords": ["ros", "gazebo", "slam", "kalman", "pid", "lqr", "kinematics"]},
    {"skill": "CAD, Makerspace Fabrication, Mechanics & MEMS", "cat": "Robotics & Cyber-Physical", "keywords": ["cad", "solidworks", "3d printing", "mems", "stress", "fluid"]},
    {"skill": "Wet-Lab Molecular, Cellular & Bioprocess Techniques", "cat": "Bioengineering & MedTech", "keywords": ["pcr", "electrophoresis", "wet-lab", "bioreactor", "cell culture", "sds-page"]},
    {"skill": "Bioinformatics, Multi-Omics, Cytoscape & Network Medicine", "cat": "Bioengineering & MedTech", "keywords": ["blast", "cytoscape", "omics", "phylogenetics", "crispr", " sequence"]},
    {"skill": "Biosensors, Microfluidics & Medical Diagnostic Imaging", "cat": "Bioengineering & MedTech", "keywords": ["biosensor", "microfluidics", "lab-on-chip", "mri", "ultrasound", "ecg"]},
    {"skill": "Cryptography, Network Security & Cloud/SDN (AWS/Azure)", "cat": "Systems & Security", "keywords": ["cryptography", "aes", "rsa", "blockchain", "sdn", "aws", "azure", "tls"]},
    {"skill": "Venture Finance, Cap Tables, Corporate Strategy & PMF", "cat": "Entrepreneurship & Business", "keywords": ["venture capital", "cap table", "unit economics", "product-market fit", "dcf"]},
    {"skill": "Human-Centered Design, Empathy & Grand Challenge Fieldwork", "cat": "Humanities, Design & Leadership", "keywords": ["empathy", "design thinking", "grand challenge", "stakeholder", "mvp"]},
    {"skill": "Critical Philosophy, Ethics, Storytelling & Public Comm", "cat": "Humanities, Design & Leadership", "keywords": ["philosophy", "ethics", "communication", "narrative", "human values"]}
]

CPC_CAREER_ROLES = [
    {
        "id": "ML_ENG",
        "title": "AI / Machine Learning Engineer",
        "track": "CSAI",
        "summary": "Designs, trains, and deploys deep learning, computer vision, NLP, and generative AI systems.",
        "core_skills": [0, 3, 4, 6, 8],
        "core_courses": ["FM111", "FM121", "FM211", "AI3011", "AI3001", "AI3103", "AI3105", "AI3022", "CS4103", "AI4101"],
        "key_tools": ["Python", "PyTorch", "CUDA / GPU", "Transformers & LLMs", "NumPy / SciPy"]
    },
    {
        "id": "DATA_ECON",
        "title": "Data Scientist & Quantitative Economist",
        "track": "DSEB",
        "summary": "Applies statistical inference, causal econometrics, and machine learning to financial, policy, and business decisions.",
        "core_skills": [0, 2, 8, 9, 17],
        "core_courses": ["FM133", "FM217", "DS3001", "DS2004", "EC3002", "EC3001M", "EC2002", "DS3101", "DS3002", "DS4102"],
        "key_tools": ["Python", "R & Stata", "Causal Inference", "Time-Series & Panel Data", "SQL / Visualization"]
    },
    {
        "id": "SWE_CLOUD",
        "title": "Full-Stack, Cloud & Security Architect",
        "track": "CSAI",
        "summary": "Builds scalable distributed software systems, cloud infrastructure, compilers, and cryptographic security protocols.",
        "core_skills": [0, 1, 4, 5, 16],
        "core_courses": ["FM111", "FM121", "CS2001", "CS2022", "FOCS201", "AIPD201", "CS3022", "CS3004", "CS4102", "CS4104"],
        "key_tools": ["C / C++", "Python", "Linux / Git", "AWS / Cloud & SDN", "Cryptography & TLS"]
    },
    {
        "id": "ROBOTICS_ENG",
        "title": "Robotics & Autonomous Systems Engineer",
        "track": "RCPS",
        "summary": "Develops mechatronic hardware, embedded firmware, SLAM navigation, and nonlinear control for autonomous robots and drones.",
        "core_skills": [1, 7, 10, 11, 12],
        "core_courses": ["FM113", "FM214", "MECH201", "CP2003", "RO2004", "RO3001", "CP3102", "RO3002", "RO3003", "RO4102"],
        "key_tools": ["ROS / Gazebo", "C++ & Embedded MCUs", "MATLAB / Simulink", "CAD & SolidWorks", "SLAM & Kalman Filters"]
    },
    {
        "id": "BIOMED_COMP",
        "title": "Bioinformatics & MedTech Systems Engineer",
        "track": "BSE",
        "summary": "Combines multi-omics bioinformatics, microfluidic biosensors, medical imaging, and computational modeling for healthcare.",
        "core_skills": [0, 8, 13, 14, 15],
        "core_courses": ["FM119", "FM123", "BE2001", "BE2002", "BE2006", "BE3001", "BE3002", "BE3003", "BE3007", "BE4102"],
        "key_tools": ["Bioinformatics & BLAST", "Python & R", "Microfluidics & Biosensors", "Medical Imaging", "Wet-Lab Protocols"]
    },
    {
        "id": "TECH_PM",
        "title": "AI / Tech Product Manager & Venture Builder",
        "track": "ETHUM",
        "summary": "Leads human-centered product discovery, AI product strategy, go-to-market execution, and deep-tech startup creation.",
        "core_skills": [0, 9, 17, 18, 19],
        "core_courses": ["FM102", "IL122", "IL213", "AIPD201", "ET2001", "ET2002", "ET3001", "ET3002", "BU3002", "ET3101"],
        "key_tools": ["Human-Centered Design", "Product Roadmapping", "AI Prototyping", "Venture Finance & Unit Economics", "Stakeholder Pitching"]
    },
    {
        "id": "STRAT_CONSULT",
        "title": "Strategy, Finance & Public Policy Consultant",
        "track": "DSEB",
        "summary": "Advises organizations and governments using game theory, corporate finance, behavioral economics, and data storytelling.",
        "core_skills": [2, 8, 9, 17, 19],
        "core_courses": ["FM133", "ICE2", "BU2001", "EC3002", "EC2002", "BU3001", "EC3101", "BU3003", "EC3104", "DS3004"],
        "key_tools": ["Game Theory & Strategy", "Financial Modeling & DCF", "Econometric Policy Analysis", "Executive Storytelling"]
    },
    {
        "id": "RD_FELLOW",
        "title": "Interdisciplinary R&D & Graduate Research Fellow",
        "track": "FOUND",
        "summary": "Prepares for Ph.D. programs and frontier R&D labs through mathematical modeling, scientific computing, and research capstones.",
        "core_skills": [0, 3, 7, 8, 19],
        "core_courses": ["FM116", "FM133", "FM211", "FM217", "AI3011", "RO2004", "BE3003", "AI3105", "SCICOMM", "AI4102"],
        "key_tools": ["Mathematical Proofs & Modeling", "Scientific Python / LaTeX", "Experimental Design", "Research Communication"]
    }
]
