import subprocess

# Define file paths
latex_file_path = "ATS_Resume.tex"
pdf_file_path = "ATS_Resume.pdf"

# Save the LaTeX content to a .tex file
latex_content = r"""
\documentclass[a4paper,10pt]{article}
\usepackage[a4paper,margin=1in]{geometry}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage{xcolor}

\titleformat{\section}{\large\bfseries}{}{0em}{}[\titlerule]

\begin{document}

\begin{center}
    {\LARGE \textbf{Yash Mahale}} \\
    \textbf{Software Engineer | Cloud \& Networking Enthusiast} \\
    Karnataka, India | \href{mailto:yashmahale1702@gmail.com}{yashmahale1702@gmail.com} | 9741853901 \\
    \href{https://linkedin.com/in/yash-mahale}{LinkedIn} | \href{https://github.com/YashMahale1702}{GitHub}
\end{center}

\section*{Profile}
Electronics and Communication graduate with a strong foundation in software development, networking, and cloud computing. 
Experienced in Linux, networking protocols, and cloud technologies. Passionate about troubleshooting and optimizing systems for performance and security. 
Adept at model-based development and automation. Seeking to leverage my expertise in a Cloud Support role.

\section*{Skills}
\textbf{Cloud \& Networking}: AWS (EC2, S3, IAM, CloudWatch), TCP/IP, DNS, DHCP, VPN, Load Balancing, Firewalls \\
\textbf{Operating Systems}: Linux (Ubuntu, RedHat), Windows \\
\textbf{Programming \& Scripting}: Python, Java, C, C++, Shell Scripting \\
\textbf{Monitoring \& Debugging}: Wireshark, Postman, Log Analysis, System Troubleshooting \\
\textbf{Software Development}: Model-Based Development (MATLAB Simulink), API Integration \\
\textbf{Version Control \& Tools}: Git, GitLab, Jira, Confluence

\section*{Professional Experience}
\textbf{Mercedes-Benz R\&D India, Bangalore}

\textbf{Software Architect} \hfill Sep 2024 – Present  \\
- Designed and developed \textbf{AUTOSAR-based software architecture}, ensuring scalability and robustness.  \\
- Optimized \textbf{power efficiency} in automotive applications, reducing energy consumption by 5\%.  \\
- Integrated \textbf{cloud-based monitoring} for real-time diagnostics and predictive maintenance.  \\

\textbf{Graduate Engineer Trainee (GET)} \hfill Aug 2023 – Aug 2024  \\
- Led model-based software development for \textbf{Load Collective Data}, enhancing vehicle component efficiency.  \\
- Developed \textbf{Python-based automation tools}, reducing testing time by 90\%.  \\

\textbf{Software Trainee} \hfill Mar 2023 – Jul 2023  \\
- Built a tool optimizing code runtime, enhancing \textbf{power efficiency for green vehicles}.  \\
- Automated system debugging using \textbf{Python and Shell scripting}, improving turnaround time by 50\%.  \\

\section*{Education}
\textbf{KLE Technological University, Hubli, India} \\
B.E. in Electronics \& Communication | CGPA: 9.43 | 2019 – 2023  \\

\section*{Projects}
- \textbf{5G Network Slicing Simulation}: Configured use cases per 3GPP standards using SliceSim.  \\
- \textbf{User Authentication via Blockchain}: Developed authentication system on Ethereum Goerli Testnet.  \\
- \textbf{Automated Testing Framework}: Reduced manual testing time from \textbf{2 days to 2 minutes} via Python.  \\
- \textbf{HexDump Extractor for ECUs}: Designed a Python tool to extract and translate ECU logs efficiently.  \\

\section*{Certifications \& Training}
- \textbf{AWS Certified Cloud Practitioner (In Progress)}  \\
- \textbf{Juniper Networks Certified Associate, Junos (JNCIA-Junos)}  \\
- \textbf{Networking Essentials – Cisco}  \\
- \textbf{Data Structures \& Algorithms – Coursera}  \\

\section*{Achievements}
- 4⭐ on HackerRank in \textbf{C, C++ and Problem Solving}  \\
- Qualified for \textbf{Phase 2 of Mercedes TechSign Challenge}  \\
- Google Developer Student Club (GDSC) Core Member (2020-21)  \\

\end{document}
"""

# Write LaTeX content to a file
with open(latex_file_path, "w", encoding="utf-8") as f:
    f.write(latex_content)

# Compile the LaTeX file into a PDF
result = subprocess.run(["pdflatex", "-output-directory=./", latex_file_path], capture_output=True, text=True)

# Check if the compilation was successful
if result.returncode != 0:
    print("Error during LaTeX compilation:")
    print(result.stdout)
    print(result.stderr)
else:
    print("LaTeX compilation successful. PDF generated at:", pdf_file_path)

# Provide the generated PDF file path
pdf_file_path
