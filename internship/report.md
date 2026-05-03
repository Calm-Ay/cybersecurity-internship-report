# Cyber Security Internship Report

## 1. Introduction

During my cybersecurity internship at Redynox, I worked on two introductory security tasks designed to build practical knowledge in network security and web application security. The first task focused on understanding common network threats, implementing basic protective measures, and observing network traffic using Wireshark. The second task focused on studying common web application vulnerabilities using an intentionally vulnerable application and OWASP ZAP. The third task focused on professional engagement through LinkedIn by interacting with cybersecurity-related content and documenting visible participation.

The objective of these tasks was to strengthen my understanding of foundational cybersecurity concepts, gain hands-on experience with widely used security tools, improve my ability to communicate cybersecurity ideas professionally, and develop the ability to document findings in a clear and professional manner.

## 2. Task Overview

### 2.1 Task 1: Introduction to Network Security Basics

**Objective of the task**

To understand the basics of network security by researching common network threats, implementing basic security measures, and monitoring network traffic in a small network environment.

**Tools and methods used**

- UFW firewall on Parrot OS
- Wireshark
- Local wireless network environment
- Research on network threats and security best practices

**Steps taken to complete the task**

1. Researched common network threats such as viruses, worms, trojans, and phishing attacks.
2. Studied basic security concepts including firewalls, encryption, and secure network configurations.
3. Reviewed the security configuration of the local system and network environment.
4. Checked the firewall status and found that the firewall was initially inactive.
5. Enabled UFW and verified that the firewall became active and enabled on system startup.
6. Considered the importance of secure Wi-Fi encryption such as WPA2 or WPA3 and the need to avoid default administrative passwords on network devices.
7. Captured and analyzed network traffic using Wireshark on the `wlo1` interface.
8. Identified DNS, TLS, and ICMP traffic during normal browsing and connectivity activity.
9. Reviewed the captured traffic to determine whether any unusual or suspicious patterns were present.
10. Reflected on the importance of security best practices and possible improvements for larger networks.

**Challenges faced and how they were overcome**

One challenge during this task was understanding how to distinguish between different protocol types in Wireshark and determine whether the traffic was normal or suspicious. This was addressed by applying display filters for common protocols such as DNS, TLS, and ICMP and then reviewing the meaning of each protocol in the context of normal browsing activity.

Another challenge was translating general security concepts into practical defensive actions. This was overcome by checking the current firewall status, enabling the firewall, and relating secure configuration concepts to the local network environment.

**Results and outcomes**

- Developed a clearer understanding of major network threats.
- Verified that basic network protection measures improve the security posture of a small environment.
- Successfully enabled a previously inactive firewall and confirmed that it was active and enabled on startup.
- Gained experience using Wireshark to inspect and interpret live network traffic.
- Observed DNS, TLS, and ICMP traffic and confirmed that no suspicious traffic was identified during the capture period.

**Summary of researched network threats**

Network threats come in different forms and affect systems in different ways. A **virus** is malicious code that attaches itself to legitimate files or programs and spreads when those files are executed. A **worm** is a self-replicating type of malware that spreads across networks without requiring user interaction. A **trojan** is malicious software disguised as something legitimate in order to trick users into installing it. **Phishing** is a social engineering attack that attempts to steal sensitive information such as passwords or financial data by pretending to be a trusted source.

**Basic security concepts studied**

A **firewall** is a security control that filters network traffic and helps block unauthorized access. **Encryption** protects data by making it unreadable to unauthorized parties; in network use, this helps protect data in transit. **Secure network configuration** includes practices such as changing default passwords, using strong unique credentials, enabling modern wireless encryption, and reducing unnecessary exposure of services.

**Security measures implemented and why**

During the initial review, the system firewall was found to be inactive. To improve host security, UFW was enabled. After enabling it, the system confirmed that the firewall was active and configured to start automatically on boot. This basic security measure helps reduce unauthorized access and improves the overall protection of the host system.

Secure configuration practices were also considered as part of the task. The review noted the importance of using WPA2 or WPA3 wireless encryption to protect Wi-Fi communications and the importance of changing default administrative passwords on network devices. Default credentials are widely known and can be easily exploited by attackers, so replacing them with stronger unique passwords significantly improves security.

**Network traffic monitoring and findings**

Network traffic was captured using Wireshark on the `wlo1` wireless network interface. During the capture, normal user activity such as web browsing was performed in order to generate observable network traffic.

**Figures referenced in this section**

**Figure 1: UFW firewall enabled successfully on the Parrot OS system.**

![Figure 1: UFW firewall enabled successfully on the Parrot OS system.](screenshots/task1-firewall-enabled.jpg)

**Figure 2: Wireshark interface selection screen showing the wireless interface used for packet capture.**

![Figure 2: Wireshark interface selection screen showing the wireless interface used for packet capture.](screenshots/task1-wireshark-interface.jpg)

**Figure 3: General Wireshark packet capture on the wireless interface showing multiple protocol types during normal browsing activity.**

![Figure 3: General Wireshark packet capture on the wireless interface showing multiple protocol types during normal browsing activity.](screenshots/task1-wireshark-overview.jpg)

**Figure 4: DNS traffic observed in Wireshark, showing domain name queries and responses during browsing activity.**

![Figure 4: DNS traffic observed in Wireshark, showing domain name queries and responses during browsing activity.](screenshots/task1-dns.jpg)

**Figure 5: TLS traffic observed in Wireshark, showing encrypted communication between the local system and remote services.**

![Figure 5: TLS traffic observed in Wireshark, showing encrypted communication between the local system and remote services.](screenshots/task1-tls.jpg)

**Figure 6: ICMP traffic observed in Wireshark, including echo request and echo reply packets used for connectivity testing.**

![Figure 6: ICMP traffic observed in Wireshark, including echo request and echo reply packets used for connectivity testing.](screenshots/task1-icmp.jpg)

**Figure 7 (optional): Ping command used to generate ICMP traffic for capture and analysis in Wireshark.**

![Figure 7: Ping command used to generate ICMP traffic for capture and analysis in Wireshark.](screenshots/task1-ping-support.jpg)

The captured traffic included **DNS**, **TLS**, and **ICMP** packets. DNS traffic showed the system resolving domain names into IP addresses before connecting to web services. TLS traffic indicated that web communications were encrypted, which is an important security measure for protecting data in transit. ICMP traffic was also observed and was consistent with normal network diagnostic or reachability behavior.

No suspicious or clearly malicious traffic was identified during the observation period. This suggests that the captured traffic represented normal network behavior. Understanding this baseline is important because it helps security practitioners recognize unusual traffic patterns that may indicate threats in more advanced scenarios.

**How the implemented measures help protect the network**

The implemented security measures help reduce the likelihood of unauthorized access and improve the safety of the network environment. Enabling the firewall adds host-based filtering that can block unwanted inbound connections. Secure wireless encryption such as WPA2 or WPA3 helps prevent unauthorized users from easily intercepting or joining the network. Monitoring traffic with Wireshark provides visibility into how devices communicate, making it easier to identify both normal behavior and possible anomalies. Together, these measures form a basic but important foundation for network security.

**Additional security measures for a larger network**

In a larger and more complex network, additional protections would be necessary. These may include intrusion detection and prevention systems, network segmentation, centralized logging, multi-factor authentication, endpoint protection, access control policies, regular patch management, and continuous monitoring. Larger environments require layered security controls because they have more users, devices, services, and attack surfaces.

**Educating others about network security**

To educate others about the importance of network security in everyday use, I would focus on simple and practical advice. I would encourage people to use strong unique passwords, enable firewalls, keep software updated, avoid suspicious links and emails, and use secure Wi-Fi encryption. I would explain that many cyber threats succeed because basic precautions are ignored, so small security habits can make a major difference in protecting personal and organizational data.

### 2.2 Task 2: Introduction to Web Application Security

**Objective of the task**

To learn about common web application vulnerabilities by analyzing an intentionally vulnerable web application using OWASP ZAP.

**Tools and methods used**

- OWASP ZAP
- WebGoat (or another intentionally vulnerable web application)
- Manual interaction with vulnerable input fields and forms

**Steps taken to complete the task**

1. Set up an intentionally vulnerable local web application for testing.
2. Configured OWASP ZAP to analyze the application.
3. Scanned the application for basic web security issues.
4. Focused on examples related to SQL Injection, Cross-Site Scripting (XSS), and Cross-Site Request Forgery (CSRF).
5. Reviewed vulnerability descriptions and tested basic exploitation steps in the lab environment.
6. Documented the findings, their risks, and simple mitigation strategies.

**Challenges faced and how they were overcome**

- Setting up the vulnerable application and ensuring tool compatibility required system preparation.
- Understanding how to safely demonstrate vulnerabilities required staying within the local intentionally vulnerable environment.
- Interpreting lesson content and correlating browser behavior with proxy output required careful observation of requests, responses, and page behavior.

**Web application testing process and findings**

The vulnerable application was accessed locally through WebGoat and reviewed using OWASP ZAP. ZAP provided visibility into the target structure, requests, and responses generated while interacting with the lessons. This made it easier to observe how insecure input handling and weak request validation could expose applications to attack.

Examples related to **SQL Injection**, **Cross-Site Scripting (XSS)**, and **Cross-Site Request Forgery (CSRF)** were demonstrated during the lab. In the SQL Injection lesson, the exercise showed how unsafe handling of user-supplied input in authentication or query contexts can allow an attacker to interfere with database logic. This highlights the risk of building database queries directly from untrusted input. In the XSS lesson, input supplied through the application was reflected or stored in a way that allowed script-related behavior to be tested, showing how untrusted input can affect other users or the application interface if it is not properly sanitized or encoded. In the CSRF lesson, the exercise demonstrated how a forged request or automatically submitted form could cause an authenticated user’s browser to perform an action without the user intentionally approving it.

OWASP ZAP helped support this analysis by showing the HTTP messages associated with the testing process. Reviewing the request and response data made it easier to understand where input was accepted and how the application responded under insecure conditions.

**Mitigation notes**

- **SQL Injection mitigation:** Use parameterized queries or prepared statements, validate server-side input, avoid building SQL statements directly from user data, and apply least-privilege database permissions.
- **XSS mitigation:** Validate and sanitize user input, apply output encoding, use secure templating practices, and consider Content Security Policy (CSP) to reduce the impact of injected scripts.
- **CSRF mitigation:** Use anti-CSRF tokens, enforce same-site cookie protections where appropriate, verify request origin, and require re-authentication or confirmation for sensitive actions.
- **General secure development practices:** Validate input on the server side, apply least privilege, review authentication and session handling, and test regularly with security tools.

**Figures referenced in this section**

**Figure 8: WebGoat application running locally and ready for testing.**

![Figure 8: WebGoat application running locally and ready for testing.](screenshots/task2-webgoat-home.jpg)

**Figure 9: OWASP ZAP showing the WebGoat target and captured traffic during testing.**

![Figure 9: OWASP ZAP showing the WebGoat target and captured traffic during testing.](screenshots/task2-zap-target.jpg)

**Figure 10: WebGoat SQL Injection reference or guidance page used during the lesson.**

![Figure 10: WebGoat SQL Injection reference or guidance page used during the lesson.](screenshots/task2-sql-reference.jpg)

**Figure 11: WebGoat SQL Injection lesson interface used to test unsafe input handling.**

![Figure 11: WebGoat SQL Injection lesson interface used to test unsafe input handling.](screenshots/task2-sql-lesson.jpg)

**Figure 12: SQL Injection payload or login-bypass style input demonstrated in the lab environment.**

![Figure 12: SQL Injection payload or login-bypass style input demonstrated in the lab environment.](screenshots/task2-sql-payload.jpg)

**Figure 13: WebGoat Cross-Site Scripting lesson showing user-controlled input used for XSS testing.**

![Figure 13: WebGoat Cross-Site Scripting lesson showing user-controlled input used for XSS testing.](screenshots/task2-xss-input.jpg)

**Figure 14: OWASP ZAP response view providing evidence related to the XSS lesson interaction.**

![Figure 14: OWASP ZAP response view providing evidence related to the XSS lesson interaction.](screenshots/task2-xss-zap-evidence.jpg)

**Figure 15: WebGoat Cross-Site Request Forgery lesson page used during CSRF testing.**

![Figure 15: WebGoat Cross-Site Request Forgery lesson page used during CSRF testing.](screenshots/task2-csrf-lesson.jpg)

**Figure 16: Forged HTML form example used to demonstrate the CSRF concept in the lab environment.**

![Figure 16: Forged HTML form example used to demonstrate the CSRF concept in the lab environment.](screenshots/task2-csrf-form.jpg)

**Results and outcomes**

- Built practical familiarity with core web application vulnerabilities.
- Learned how security tools can assist with identifying and understanding flaws.
- Improved the ability to explain risk and recommend mitigations.
- Gained clearer practical understanding of SQL Injection, XSS, and CSRF through direct lab interaction and proxy observation.

### 2.3 Task 3: LinkedIn Profile Engagement

**Objective of the task**

To enhance my professional presence on LinkedIn by engaging with cybersecurity-related content and interacting with the Redynox LinkedIn page.

**Tools and platforms used**

- LinkedIn
- Redynox LinkedIn company page
- Personal LinkedIn profile

**Steps taken to complete the task**

1. Visited the Redynox LinkedIn company page.
2. Followed Redynox to stay updated on company activities and cybersecurity-related content.
3. Shared a personalized LinkedIn post about my internship experience.
4. Created another post discussing the importance of cybersecurity and mentioned Redynox.
5. Captured screenshots as evidence of the engagement activities completed where available.

**Challenges faced and how they were overcome**

One challenge during this task was creating posts that sounded professional while still feeling personal and genuine. This was addressed by reflecting on the internship experience, using clear and simple language, and focusing on the importance of cybersecurity in a way that would be meaningful to a professional audience.

Another challenge was understanding how professional engagement on social platforms contributes to career growth. This was overcome by treating LinkedIn not only as a social platform, but also as a space for networking, visibility, and professional communication.

**Results and outcomes**

- Improved my professional online presence.
- Increased my engagement with cybersecurity-related content.
- Strengthened the visibility of my internship experience in a professional setting.
- Built confidence in communicating cybersecurity topics to a broader audience.

**Reflection on the task**

This task showed that professional growth in cybersecurity is not limited to technical skills alone. Building an online professional presence, following organizations, and sharing ideas publicly are also important for long-term career development. LinkedIn can be used not only for networking, but also for demonstrating active learning, industry interest, and professional communication skills.

**Figures referenced in this section**

**Figure 17: Redynox LinkedIn company page followed successfully.**

![Figure 17: Redynox LinkedIn company page followed successfully.](screenshots/task3-redynox-followed.jpg)

**Figure 18: Personalized LinkedIn post about the internship experience.**

![Figure 18: Personalized LinkedIn post about the internship experience.](screenshots/task3-internship-post.jpg)

The screenshots above provide evidence of the completed follow action and the internship-related LinkedIn post. Additional engagement activity described in the task was also carried out as part of the overall professional engagement exercise.

## 3. Conclusion

This internship task provided useful hands-on exposure to essential cybersecurity concepts and professional development practices. Through the network security task, I learned how common threats affect systems and how basic protections such as firewalls, secure passwords, and encryption contribute to defense. Through the web application security task, I gained practical understanding of how vulnerabilities such as SQL Injection, XSS, and CSRF can appear in web applications and why secure development practices matter. Through the LinkedIn engagement task, I also learned the importance of presenting professional experiences clearly and participating in cybersecurity conversations within a public professional platform.

Overall, the internship improved my technical awareness, strengthened my ability to use cybersecurity tools, developed my confidence in communicating cybersecurity topics professionally, and helped me practice documenting security work clearly and honestly based on the evidence gathered during each task.

## 4. Closing Remarks

I appreciate the opportunity to complete these tasks as part of my internship. The exercises were valuable for building foundational skills in both network and web application security. For future interns, it may be helpful to provide a short recommended setup guide for the required tools so that more time can be spent on learning and analysis.
