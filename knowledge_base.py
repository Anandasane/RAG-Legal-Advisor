"""
Indian Cyber Law Knowledge Base
================================
Structured legal content for Indian cyber laws.
Used to populate the vector store when PDF documents are unavailable.
"""

INDIAN_CYBERLAW_KNOWLEDGE = [

    # ──────────────────────────────────────────────
    # IT ACT 2000 - CORE SECTIONS
    # ──────────────────────────────────────────────
    {
        "text": """Section 43 of the Information Technology Act 2000 deals with Penalty and Compensation for damage to computer, computer system, etc.
If any person without permission of the owner or any other person who is in charge of a computer, computer system or computer network:
(a) accesses or secures access to such computer, computer system or computer network;
(b) downloads, copies or extracts any data, computer database or information from such computer system or computer network;
(c) introduces or causes to be introduced any computer contaminant or computer virus into any computer, computer system or computer network;
(d) damages or causes to be damaged any computer, computer system or computer network, data, computer data base or any other programmes;
(e) disrupts or causes disruption of any computer, computer system or computer network;
(f) denies or causes the denial of access to any person authorised to access any computer, computer system or computer network;
(g) provides any assistance to any person to facilitate access to a computer, computer system or computer network in contravention;
(h) charges the services availed of by a person to the account of another person by tampering with or manipulating any computer system or computer network,
he shall be liable to pay damages by way of compensation to the person so affected.""",
        "source": "IT Act 2000",
        "section": "Section 43",
        "type": "statute",
        "jurisdiction": "India",
        "category": "civil_liability",
        "keywords": "unauthorized access, damage, computer system, compensation, penalty"
    },

    {
        "text": """Section 43A of the Information Technology Act 2000 (inserted by IT Amendment Act 2008) deals with Compensation for failure to protect data.
Where a body corporate, possessing, dealing or handling any sensitive personal data or information in a computer resource which it owns, controls or operates, is negligent in implementing and maintaining reasonable security practices and procedures and thereby causes wrongful loss or wrongful gain to any person, such body corporate shall be liable to pay damages by way of compensation to the person so affected.
'Reasonable security practices and procedures' means security practices and procedures designed to protect such information from unauthorised access, damage, use, modification, disclosure or impairment as may be specified in an agreement between the parties or as may be specified in any law for the time being in force, including the SPDI Rules 2011.""",
        "source": "IT Act 2000",
        "section": "Section 43A",
        "type": "statute",
        "jurisdiction": "India",
        "category": "data_protection",
        "keywords": "data protection, sensitive personal data, body corporate, negligence, compensation"
    },

    {
        "text": """Section 65 of the Information Technology Act 2000 deals with Tampering with computer source documents.
Whoever knowingly or intentionally conceals, destroys or alters or intentionally or knowingly causes another to conceal, destroy or alter any computer source code used for a computer, computer programme, computer system or computer network, when the computer source code is required to be kept or maintained by law for the time being in force, shall be punishable with imprisonment up to three years, or with fine which may extend up to two lakh rupees, or with both.
Computer source code means the listing of programmes, computer commands, design and layout and programme analysis of computer resource in any form.""",
        "source": "IT Act 2000",
        "section": "Section 65",
        "type": "statute",
        "jurisdiction": "India",
        "category": "criminal_offence",
        "keywords": "source code tampering, computer programme, imprisonment, fine"
    },

    {
        "text": """Section 66 of the Information Technology Act 2000 deals with Computer related offences.
If any person, dishonestly or fraudulently, does any act referred to in section 43, he shall be punishable with imprisonment for a term which may extend to three years or with fine which may extend to five lakh rupees or with both.
This section criminalizes the civil wrongs listed under Section 43 when done dishonestly or fraudulently. Key elements: (1) the act must fall within Section 43, (2) it must be done dishonestly or fraudulently as defined under IPC.""",
        "source": "IT Act 2000",
        "section": "Section 66",
        "type": "statute",
        "jurisdiction": "India",
        "category": "criminal_offence",
        "keywords": "hacking, computer offence, dishonest, fraudulent, imprisonment"
    },

    {
        "text": """Section 66A of the Information Technology Act 2000 — Punishment for sending offensive messages through communication service.
This section was struck down as unconstitutional by the Supreme Court of India in Shreya Singhal v. Union of India (2015) AIR 2015 SC 1523.
The Supreme Court held that Section 66A violated Article 19(1)(a) of the Constitution (Freedom of Speech and Expression) as it was vague, overbroad and capable of misuse. Any person convicted under Section 66A after this judgment must be released. The section has been declared void ab initio.""",
        "source": "IT Act 2000 / Supreme Court",
        "section": "Section 66A",
        "type": "case_law",
        "jurisdiction": "India",
        "category": "constitutional_law",
        "keywords": "offensive messages, freedom of speech, unconstitutional, Shreya Singhal, void"
    },

    {
        "text": """Section 66B of the Information Technology Act 2000 deals with Punishment for dishonestly receiving stolen computer resource or communication device.
Whoever dishonestly receives or retains any stolen computer resource or communication device knowing or having reason to believe the same to be stolen computer resource or communication device, shall be punished with imprisonment of either description for a term which may extend to three years or with fine which may extend to one lakh rupees or with both.""",
        "source": "IT Act 2000",
        "section": "Section 66B",
        "type": "statute",
        "jurisdiction": "India",
        "category": "criminal_offence",
        "keywords": "stolen computer, stolen device, dishonest receipt, imprisonment"
    },

    {
        "text": """Section 66C of the Information Technology Act 2000 deals with Punishment for Identity Theft.
Whoever, fraudulently or dishonestly makes use of the electronic signature, password or any other unique identification feature of any other person, shall be punished with imprisonment of either description for a term which may extend to three years and shall also be liable to fine which may extend to one lakh rupees.
This covers: password theft, OTP misuse, biometric data misuse, digital signature misuse, using someone else's login credentials.""",
        "source": "IT Act 2000",
        "section": "Section 66C",
        "type": "statute",
        "jurisdiction": "India",
        "category": "identity_theft",
        "keywords": "identity theft, electronic signature, password misuse, unique identification, fraud"
    },

    {
        "text": """Section 66D of the Information Technology Act 2000 deals with Punishment for cheating by personation by using computer resource.
Whoever, by means of any communication device or computer resource cheats by personation, shall be punished with imprisonment of either description for a term which may extend to three years and shall also be liable to fine which may extend to one lakh rupees.
This section covers: fake social media profiles, impersonation on online platforms, phishing attacks involving false identity, online fraud through fake identities.""",
        "source": "IT Act 2000",
        "section": "Section 66D",
        "type": "statute",
        "jurisdiction": "India",
        "category": "cyber_fraud",
        "keywords": "cheating, personation, impersonation, computer resource, phishing, fake profile"
    },

    {
        "text": """Section 66E of the Information Technology Act 2000 deals with Punishment for violation of privacy.
Whoever, intentionally or knowingly captures, publishes or transmits the image of a private area of any person without his or her consent, under circumstances violating the privacy of that person, shall be punished with imprisonment which may extend to three years or with fine not exceeding two lakh rupees, or with both.
'Private area' means the naked or undergarment clad genitals, pubic area, buttocks or female breast.
'Publishes' means reproduction in the printed or electronic form and making it available for public.
This section is used in cases of voyeurism, upskirt photography, non-consensual intimate image sharing.""",
        "source": "IT Act 2000",
        "section": "Section 66E",
        "type": "statute",
        "jurisdiction": "India",
        "category": "privacy",
        "keywords": "privacy violation, voyeurism, private area, image capture, non-consensual"
    },

    {
        "text": """Section 66F of the Information Technology Act 2000 deals with Punishment for cyber terrorism.
(1) Whoever commits or conspires to commit cyber terrorism shall be punishable with imprisonment which may extend to imprisonment for life.
A person commits cyber terrorism if he: with intent to threaten the unity, integrity, security or sovereignty of India or to strike terror in the people or any section of the people, denies or causes the denial of access to any person authorised to access computer resource; or attempts to penetrate or access a computer resource without authorisation or exceeding authorised access; or introduces or causes introduction of any computer contaminant, and by means of such conduct causes or is likely to cause death or injuries to persons or damage or destruction of property or disrupts or knowing that it is likely to cause damage or disruption of supplies or services essential to the life of the community or adversely affect the critical information infrastructure.
(2) A person who knowingly or intentionally penetrates or accesses a computer resource without authorisation or exceeding authorised access and by doing so obtains access to information that could be used to threaten the unity, integrity, security or sovereignty of India is guilty of cyber terrorism.""",
        "source": "IT Act 2000",
        "section": "Section 66F",
        "type": "statute",
        "jurisdiction": "India",
        "category": "cyber_terrorism",
        "keywords": "cyber terrorism, national security, critical infrastructure, life imprisonment"
    },

    {
        "text": """Section 67 of the Information Technology Act 2000 deals with Punishment for publishing or transmitting obscene material in electronic form.
Whoever publishes or transmits or causes to be published or transmitted in the electronic form, any material which is lascivious or appeals to the prurient interest or if its effect is such as to tend to deprave and corrupt persons who are likely, having regard to all relevant circumstances, to read, see or hear the matter contained or embodied in it, shall be punished on first conviction with imprisonment of either description for a term which may extend to three years and with fine which may extend to five lakh rupees and in the event of second or subsequent conviction with imprisonment for a term which may extend to five years and also with fine which may extend to ten lakh rupees.""",
        "source": "IT Act 2000",
        "section": "Section 67",
        "type": "statute",
        "jurisdiction": "India",
        "category": "obscenity",
        "keywords": "obscene material, pornography, electronic form, publish, transmit, lascivious"
    },

    {
        "text": """Section 67A of the Information Technology Act 2000 deals with Punishment for publishing or transmitting of material containing sexually explicit act, etc. in electronic form.
Whoever publishes or transmits or causes to be published or transmitted in the electronic form any material which contains sexually explicit act or conduct shall be punished on first conviction with imprisonment of either description for a term which may extend to five years and with fine which may extend to ten lakh rupees and in the event of second or subsequent conviction with imprisonment for a term which may extend to seven years and also with fine which may extend to ten lakh rupees.
Exception: This section does not apply to any book, pamphlet, paper, writing, drawing, painting, representation or figure in electronic form if it is proved that such content is used for public good.""",
        "source": "IT Act 2000",
        "section": "Section 67A",
        "type": "statute",
        "jurisdiction": "India",
        "category": "obscenity",
        "keywords": "sexually explicit, electronic form, publish, five years imprisonment"
    },

    {
        "text": """Section 67B of the Information Technology Act 2000 deals with Punishment for publishing or transmitting of material depicting children in sexually explicit act, etc. in electronic form (Child Pornography).
Whoever publishes or transmits or causes to be published or transmitted material in any electronic form which depicts children engaged in sexually explicit act or conduct; or creates text or digital images, collects, seeks, browses, downloads, advertises, promotes, exchanges or distributes material in any electronic form depicting children in obscene or indecent or sexually explicit manner; or cultivates, entices or induces children to online relationship with one or more children for and on sexually explicit act or in a manner that may offend a reasonable adult on the internet, shall be punished on first conviction with imprisonment of either description for a term which may extend to five years and with fine which may extend to ten lakh rupees, and in the event of second or subsequent conviction with imprisonment for a term which may extend to seven years and also with fine which may extend to ten lakh rupees.""",
        "source": "IT Act 2000",
        "section": "Section 67B",
        "type": "statute",
        "jurisdiction": "India",
        "category": "child_protection",
        "keywords": "child pornography, CSAM, children, sexually explicit, POCSO, five years"
    },

    {
        "text": """Section 69 of the Information Technology Act 2000 deals with Power to issue directions for interception or monitoring or decryption of any information through any computer resource.
Where the Central Government or a State Government or any of its officers specially authorised by the Central Government or the State Government, as the case may be, in this behalf may, if satisfied that it is necessary or expedient to do in the interest of the sovereignty or integrity of India, defence of India, security of the State, friendly relations with foreign States or public order or for preventing incitement to the commission of any cognizable offence relating to above or for investigation of any offence, it may, subject to the provisions of sub-section (2), for reasons to be recorded in writing, by order, direct any agency of the Government to intercept, monitor or decrypt or cause to be intercepted or monitored or decrypted any information generated, transmitted, received or stored in any computer resource.""",
        "source": "IT Act 2000",
        "section": "Section 69",
        "type": "statute",
        "jurisdiction": "India",
        "category": "surveillance",
        "keywords": "surveillance, interception, monitoring, decryption, national security, government"
    },

    {
        "text": """Section 69A of the Information Technology Act 2000 deals with Power to issue directions for blocking for public access of any information through any computer resource.
Where the Central Government or any of its officers specially authorised by it in this behalf is satisfied that it is necessary or expedient so to do in the interest of sovereignty and integrity of India, defence of India, security of the State, friendly relations with foreign States or public order or for preventing incitement to the commission of any cognizable offence relating to above, it may subject to the provisions of sub-section (2), for reasons to be recorded in writing, by order, direct any agency of the Government or any intermediary to block for access by the public or cause to be blocked for access by the public any information generated, transmitted, received, stored or hosted in any computer resource.
This section was used to ban TikTok, PUBG and 200+ Chinese apps in 2020.""",
        "source": "IT Act 2000",
        "section": "Section 69A",
        "type": "statute",
        "jurisdiction": "India",
        "category": "content_blocking",
        "keywords": "website blocking, app ban, TikTok ban, public access, content removal, internet shutdown"
    },

    {
        "text": """Section 72 of the Information Technology Act 2000 deals with Breach of confidentiality and privacy.
Save as otherwise provided in this Act or any other law for the time being in force, if any person who, in pursuance of any of the powers conferred under this Act, rules or regulations made thereunder, has secured access to any electronic record, book, register, correspondence, information, document or other material without the consent of the person concerned discloses such electronic record, book, register, correspondence, information, document or other material to any other person, shall be punished with imprisonment for a term which may extend to two years, or with fine which may extend to one lakh rupees, or with both.""",
        "source": "IT Act 2000",
        "section": "Section 72",
        "type": "statute",
        "jurisdiction": "India",
        "category": "privacy",
        "keywords": "breach of confidentiality, privacy, disclosure, electronic record, two years imprisonment"
    },

    {
        "text": """Section 79 of the Information Technology Act 2000 deals with Exemption from liability of intermediary in certain cases (Safe Harbour).
(1) Notwithstanding anything contained in any law for the time being in force but subject to the provisions of sub-sections (2) and (3), an intermediary shall not be liable for any third party information, data, or communication link made available or hosted by him.
(2) The provisions of sub-section (1) shall apply if—
(a) the function of the intermediary is limited to providing access to a communication system over which information made available by third parties is transmitted or temporarily stored or hosted; or
(b) the intermediary does not initiate the transmission, select the receiver of the transmission, and select or modify the information contained in the transmission; or
(c) the intermediary observes due diligence while discharging his duties under this Act.
(3) The provisions of sub-section (1) shall not apply if— the intermediary has conspired or abetted or aided or induced the unlawful act; upon receiving actual knowledge that any information, data or communication link residing in or connected to a computer resource controlled by the intermediary is being used to commit the unlawful act, and the intermediary fails to expeditiously remove or disable access to that material.""",
        "source": "IT Act 2000",
        "section": "Section 79",
        "type": "statute",
        "jurisdiction": "India",
        "category": "intermediary_liability",
        "keywords": "safe harbour, intermediary, liability exemption, third party content, due diligence, platforms"
    },

    # ──────────────────────────────────────────────
    # IT AMENDMENT ACT 2008
    # ──────────────────────────────────────────────
    {
        "text": """The Information Technology (Amendment) Act 2008 significantly expanded the original IT Act 2000.
Key additions include:
1. New offences: Sections 66A to 66F covering identity theft, cyber terrorism, privacy violations
2. Section 43A: Corporate liability for data breaches
3. Section 69B: Monitoring of traffic data
4. Section 79 amendment: Intermediary liability framework updated
5. Introduction of the concept of 'Intermediary' and 'Due Diligence'
6. Section 84A: Encryption modes prescribed by Central Government
7. Section 84B: Punishment for abetment of offences
8. Section 84C: Punishment for attempt to commit offences
The amendment brought India closer to Budapest Convention standards on cybercrime.""",
        "source": "IT Amendment Act 2008",
        "section": "Overview",
        "type": "statute",
        "jurisdiction": "India",
        "category": "legislation",
        "keywords": "IT Amendment 2008, cyber offences, data protection, intermediary, digital India"
    },

    # ──────────────────────────────────────────────
    # INFORMATION TECHNOLOGY RULES
    # ──────────────────────────────────────────────
    {
        "text": """Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules 2021 — IT Rules 2021.
These rules were notified on February 25, 2021 and significantly expanded obligations on social media intermediaries.
KEY PROVISIONS:
Part I — Intermediary Guidelines:
- Due diligence requirements for all intermediaries
- Significant Social Media Intermediaries (SSMI): platforms with 5 million+ registered users
- SSMIs must appoint: Chief Compliance Officer (CIO), Nodal Contact Person, Resident Grievance Officer — all India-based
- Monthly compliance reports to be published
- Grievance redressal mechanism: resolve complaints within 15 days (24 hours for non-consensual intimate images)
- Traceability: messaging platforms must identify first originator of messages on law enforcement request
- Voluntary content verification mechanism (blue tick for users)
Part II — Digital Media Ethics Code:
- Publishers of news and current affairs must follow Programme Code under Cable Television Networks Act
- Three-tier grievance redressal: self-regulation, self-regulatory bodies, oversight mechanism by government""",
        "source": "IT Rules 2021",
        "section": "IT Rules 2021",
        "type": "rules",
        "jurisdiction": "India",
        "category": "intermediary_regulation",
        "keywords": "IT Rules 2021, social media, intermediary guidelines, grievance officer, SSMI, WhatsApp traceability"
    },

    {
        "text": """Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules 2011 — SPDI Rules.
These rules prescribe what constitutes Sensitive Personal Data or Information (SPDI) and the security practices for handling it.
SPDI includes: passwords; financial information like bank account, credit card details; physical, physiological and mental health condition; sexual orientation; medical records and history; biometric information; any detail relating to the above as provided to body corporate for providing service.
KEY OBLIGATIONS under SPDI Rules:
1. Privacy Policy: Body corporate must publish a privacy policy on its website
2. Collection limitation: Collect only information necessary for lawful purpose
3. Consent: Prior written consent required before collection of SPDI
4. Disclosure: SPDI cannot be shared with third parties without prior consent
5. Transfer: SPDI can be transferred outside India only if same level of data protection is maintained
6. Security: Implement IS/ISO/IEC 27001 standard or industry-approved security practices
7. Retention: SPDI should not be retained longer than required
8. Grievance Officer: Must appoint a Grievance Officer""",
        "source": "SPDI Rules 2011",
        "section": "SPDI Rules 2011",
        "type": "rules",
        "jurisdiction": "India",
        "category": "data_protection",
        "keywords": "SPDI, sensitive personal data, privacy policy, data collection, consent, ISO 27001, body corporate"
    },

    # ──────────────────────────────────────────────
    # DIGITAL PERSONAL DATA PROTECTION ACT 2023
    # ──────────────────────────────────────────────
    {
        "text": """The Digital Personal Data Protection Act 2023 (DPDPA) — India's comprehensive data protection law.
Received Presidential assent on August 11, 2023. The Act establishes a framework for processing digital personal data.
KEY DEFINITIONS:
- Personal Data: Any data about an individual who is identifiable by or in relation to such data
- Data Fiduciary: Person who determines the purpose and means of processing personal data
- Data Processor: Person who processes personal data on behalf of a Data Fiduciary
- Data Principal: Individual to whom the personal data relates (called 'her' throughout the Act — gender neutral)
- Consent Manager: Entity enabling Data Principals to give, manage, review, and withdraw consent
RIGHTS OF DATA PRINCIPAL:
1. Right to access information about personal data being processed
2. Right to correction and erasure of personal data
3. Right to grievance redressal
4. Right to nominate another individual to exercise rights in case of death/incapacity
OBLIGATIONS OF DATA FIDUCIARY:
1. Process personal data only for lawful purpose with consent
2. Maintain accuracy and completeness of data
3. Implement appropriate security safeguards
4. Notify Data Principal and Data Protection Board in case of data breach
5. Erase personal data when purpose is fulfilled or consent withdrawn""",
        "source": "DPDPA 2023",
        "section": "DPDPA 2023 Overview",
        "type": "statute",
        "jurisdiction": "India",
        "category": "data_protection",
        "keywords": "DPDPA, data protection, personal data, consent, data fiduciary, data principal, data breach notification"
    },

    {
        "text": """Digital Personal Data Protection Act 2023 — Penalties and Enforcement.
The Act establishes the Data Protection Board of India as the adjudicatory body.
PENALTY STRUCTURE:
1. Failure to implement reasonable security safeguards leading to personal data breach: up to ₹250 crores
2. Failure to notify Data Protection Board or affected Data Principal in case of breach: up to ₹200 crores
3. Non-fulfilment of obligations with respect to children's data: up to ₹200 crores
4. Non-fulfilment of additional obligations of Significant Data Fiduciary: up to ₹150 crores
5. Non-compliance with provisions of the Act: up to ₹50 crores
6. Breach of voluntary undertaking given to Data Protection Board: up to ₹10,000 crores
SIGNIFICANT DATA FIDUCIARY: Government may designate based on volume of data processed, sensitivity, national security risk, risk to electoral democracy, and potential impact on sovereignty.
Cross-border data transfer: Allowed except to countries notified by Central Government (blacklist approach, unlike GDPR's whitelist).""",
        "source": "DPDPA 2023",
        "section": "DPDPA 2023 Penalties",
        "type": "statute",
        "jurisdiction": "India",
        "category": "data_protection",
        "keywords": "DPDPA penalty, data breach fine, 250 crores, Data Protection Board, significant data fiduciary"
    },

    # ──────────────────────────────────────────────
    # LANDMARK CASE LAWS
    # ──────────────────────────────────────────────
    {
        "text": """Shreya Singhal v. Union of India (2015) AIR 2015 SC 1523 — Landmark Supreme Court judgment.
FACTS: Section 66A of IT Act 2000 was challenged as unconstitutional. The section punished sending 'grossly offensive' or 'menacing' messages via computer/communication devices. Two women were arrested in Maharashtra for Facebook posts criticizing a shutdown after a political leader's death.
HELD: The Supreme Court unanimously struck down Section 66A as unconstitutional.
REASONING:
1. Section 66A violated Article 19(1)(a) — Freedom of Speech and Expression
2. The terms 'grossly offensive', 'menacing', 'annoyance', 'inconvenience' were vague and subjective
3. The provision failed the test of reasonable restriction under Article 19(2) as it was overbroad
4. Distinguished between 'discussion', 'advocacy' and 'incitement' — only 'incitement' can be restricted
IMPACT:
- Section 66A declared void ab initio
- All convictions under 66A must be set aside
- Established that online speech deserves same constitutional protection as offline speech
- Landmark precedent for internet freedom in India""",
        "source": "Supreme Court of India",
        "section": "Shreya Singhal Case",
        "type": "case_law",
        "jurisdiction": "India",
        "category": "constitutional_law",
        "keywords": "Shreya Singhal, Section 66A, freedom of speech, unconstitutional, internet freedom, Article 19"
    },

    {
        "text": """Justice K.S. Puttaswamy (Retd.) v. Union of India (2017) 10 SCC 1 — Right to Privacy judgment.
FACTS: A nine-judge Constitution Bench of the Supreme Court examined whether Right to Privacy is a fundamental right under the Indian Constitution.
HELD: The Supreme Court unanimously held that Right to Privacy is a fundamental right under Article 21 of the Constitution.
KEY PRINCIPLES:
1. Privacy is intrinsic to life and liberty under Article 21
2. Informational privacy is a facet of right to privacy
3. The right to control dissemination of personal information is protected
4. Privacy has both positive and negative dimensions
5. State interference with privacy must satisfy: (a) legality — law must exist, (b) legitimate aim, (c) proportionality
IMPACT ON CYBER LAW:
- Foundation for data protection legislation in India
- Basis for challenging surveillance without legal authority
- Aadhaar biometric data challenges
- Upheld privacy in digital/electronic communications
- Led directly to drafting of Personal Data Protection Bill and subsequently DPDPA 2023""",
        "source": "Supreme Court of India",
        "section": "Puttaswamy Case",
        "type": "case_law",
        "jurisdiction": "India",
        "category": "constitutional_law",
        "keywords": "right to privacy, fundamental right, Article 21, Puttaswamy, informational privacy, Aadhaar"
    },

    {
        "text": """State of Tamil Nadu v. Suhas Katti (2004) — First conviction under IT Act 2000.
FACTS: The accused posted obscene and defamatory messages about a woman (his sister's friend) in a Yahoo group without her consent, along with her mobile number, leading to obscene calls. Complaint filed with Mumbai Cyber Cell.
HELD: Accused convicted under Section 67 of IT Act 2000 (publishing obscene material) and Section 509 IPC (words intended to insult the modesty of a woman).
SIGNIFICANCE:
- First case to be convicted under the IT Act 2000 in India
- Case was disposed of in 7 months — unprecedented speed for Indian courts
- Established the seriousness with which cyber crimes against women would be treated
- Demonstrated effectiveness of cyber crime cells
PUNISHMENT: 2 years imprisonment with fine under Section 67 IT Act; 1 year simple imprisonment under Section 509 IPC (concurrent).""",
        "source": "Chennai City Civil Court",
        "section": "Suhas Katti Case",
        "type": "case_law",
        "jurisdiction": "India",
        "category": "cyber_crime",
        "keywords": "first IT Act conviction, obscene messages, cyber harassment, women, Section 67, Suhas Katti"
    },

    {
        "text": """Bazee.com Case / Avnish Bajaj v. State (NCT of Delhi) (2005) — Landmark intermediary liability case.
FACTS: An IIT Delhi student listed a pornographic MMS clip for sale on Baazee.com (now eBay India). The MMS involved two school students. Avnish Bajaj, CEO of Baazee.com, was arrested under Section 67 of IT Act.
HELD BY DELHI HIGH COURT: Bajaj could not be held vicariously liable as CEO for content posted by a third-party user without his knowledge. The court distinguished between an intermediary's role and active participation.
SIGNIFICANCE:
- Led to amendment of Section 79 of IT Act providing Safe Harbour protection to intermediaries
- Distinguished between active and passive roles of internet platforms
- Highlighted need for clear intermediary liability framework in India
- Intermediary cannot be held liable for third-party content without actual knowledge and failure to act
- Foundation case for all subsequent platform liability discussions in India""",
        "source": "Delhi High Court",
        "section": "Avnish Bajaj / Baazee Case",
        "type": "case_law",
        "jurisdiction": "India",
        "category": "intermediary_liability",
        "keywords": "Baazee, Avnish Bajaj, intermediary liability, safe harbour, platform liability, MMS case"
    },

    # ──────────────────────────────────────────────
    # CERT-IN & REGULATORY FRAMEWORK
    # ──────────────────────────────────────────────
    {
        "text": """CERT-In (Indian Computer Emergency Response Team) — Directions 2022.
CERT-In issued directions on April 28, 2022 (effective June 27, 2022) under Section 70B(6) of IT Act.
MANDATORY REPORTING OBLIGATIONS:
All service providers, intermediaries, data centres, corporate entities, and government organisations must:
1. Report cyber incidents to CERT-In within 6 hours of noticing
2. Synchronize ICT system clocks with NTP servers of NIC/NPLT or traceable to them
3. Maintain logs for 180 days within Indian jurisdiction
4. Provide information and logs to CERT-In on demand within 6 hours
COVERED INCIDENTS (50+ types including):
- Targeted scanning/probing of critical networks
- Compromise of critical systems
- Unauthorized access to IT systems/data
- Defacement of websites
- Malicious code attacks
- Attacks on servers, network equipment
- Phishing campaigns
- Ransomware attacks
NON-COMPLIANCE: Failure to report is punishable under Section 70B(7) of IT Act — imprisonment up to 1 year or fine up to 1 lakh rupees or both.""",
        "source": "CERT-In Directions 2022",
        "section": "CERT-In Directions 2022",
        "type": "regulation",
        "jurisdiction": "India",
        "category": "incident_reporting",
        "keywords": "CERT-In, cyber incident, 6 hours reporting, log retention, 180 days, ransomware, critical infrastructure"
    },

    {
        "text": """National Cyber Security Policy 2013 — India's cybersecurity framework.
Vision: To build a secure and resilient cyberspace for citizens, businesses and Government.
KEY OBJECTIVES:
1. Create a secure cyber ecosystem
2. Create an assurance framework for design of security policies
3. Encourage open standards
4. Strengthen the regulatory framework
5. Create mechanisms for early warning, vulnerability management and response
6. Secure e-governance services
7. Protection and resilience of critical information infrastructure
8. Promote research and development in cybersecurity
9. Develop human resources through education and training
10. Create a culture of cybersecurity and privacy
IMPLEMENTATION:
- NCIIPC (National Critical Information Infrastructure Protection Centre) established for CII protection
- 24x7 National Cyber Coordination Centre (NCCC) operational
- Sector-specific Computer Emergency Response Teams (CERTs)
- Cyber Swachhta Kendra (Botnet Cleaning and Malware Analysis Centre)
India is working on an updated National Cybersecurity Strategy 2020 which has not yet been formally released.""",
        "source": "Ministry of Electronics and IT",
        "section": "National Cyber Security Policy 2013",
        "type": "policy",
        "jurisdiction": "India",
        "category": "cyber_security_policy",
        "keywords": "NCSP 2013, cybersecurity policy, NCIIPC, CERT-In, critical infrastructure, e-governance security"
    },

    # ──────────────────────────────────────────────
    # PRACTICAL GUIDANCE
    # ──────────────────────────────────────────────
    {
        "text": """How to file a cybercrime complaint in India — Practical guide.
OPTION 1 — National Cyber Crime Reporting Portal:
Website: www.cybercrime.gov.in
Available for reporting: Women/child-related cyber crimes, financial fraud, social media crimes, hacking.
Steps: Register → Login → File Complaint → Upload evidence → Get acknowledgement number
OPTION 2 — Local Cyber Crime Police Station:
Visit the nearest cyber crime cell (available in most state police headquarters and major cities)
OPTION 3 — Regular Police Station:
File FIR under Section 154 CrPC. Police cannot refuse to register FIR for cognizable offences.
OPTION 4 — Helpline:
National Cyber Crime Helpline: 1930 (for financial fraud — call immediately)
DOCUMENTS TO CARRY:
- Screenshots of the crime
- URLs/links involved
- Email headers (for email fraud)
- Bank statements (for financial fraud)
- Identity proof
- Device used (if required)
IMPORTANT: For financial fraud, call 1930 immediately — funds can be frozen within hours if reported quickly.""",
        "source": "Ministry of Home Affairs",
        "section": "Cybercrime Complaint Filing",
        "type": "practical_guide",
        "jurisdiction": "India",
        "category": "complaint_procedure",
        "keywords": "cybercrime complaint, 1930, cybercrime.gov.in, FIR, cyber cell, financial fraud reporting"
    },

    {
        "text": """Cyber crimes against women under Indian law — Legal remedies available.
APPLICABLE LAWS:
1. Section 66E IT Act — Privacy violation/voyeurism (3 years + ₹2 lakh fine)
2. Section 67 IT Act — Obscene content (3-5 years + ₹5-10 lakh fine)
3. Section 67A IT Act — Sexually explicit content (5-7 years + ₹10 lakh fine)
4. Section 354C IPC — Voyeurism (1-3 years first offence; 3-7 years repeat)
5. Section 354D IPC — Cyber stalking (3 years first offence; 5 years repeat)
6. Section 499/500 IPC — Defamation online
7. Section 509 IPC — Words/gestures to insult modesty of woman
8. Protection of Women from Domestic Violence Act 2005 — for cyber abuse by intimate partner
NON-CONSENSUAL INTIMATE IMAGE SHARING (NCII):
Also called 'revenge porn' — use Section 66E IT Act + Section 354C IPC
Report directly to platforms (Google, Meta, Twitter have removal tools)
Emergency removal: www.stopncii.org (creates hash to prevent re-upload across platforms)
DEDICATED RESOURCES:
- iCall Psychosocial Helpline: 9152987821
- Cyber Peace Foundation
- Mahila Police Volunteers Scheme""",
        "source": "Legal Framework",
        "section": "Cyber Crimes Against Women",
        "type": "practical_guide",
        "jurisdiction": "India",
        "category": "cyber_crime",
        "keywords": "cyber crime women, revenge porn, NCII, cyber stalking, harassment, Section 354D, voyeurism"
    },

    {
        "text": """Online Financial Fraud — Legal framework and remedies in India.
APPLICABLE LAWS:
1. Section 66C IT Act — Identity Theft (3 years + ₹1 lakh fine)
2. Section 66D IT Act — Cheating by Personation (3 years + ₹1 lakh fine)
3. Section 420 IPC — Cheating and dishonestly inducing delivery of property (7 years)
4. Section 463-477A IPC — Forgery provisions
5. Payment and Settlement Systems Act 2007 — for UPI/payment fraud
COMMON TYPES OF ONLINE FINANCIAL FRAUD:
- UPI/BHIM fraud (fake QR codes, collect request fraud)
- OTP sharing fraud (vishing/smishing)
- KYC fraud (fake bank officials asking for OTP)
- Investment/Ponzi schemes online
- Job/lottery/Nigeria-type scams
- Card skimming and online banking fraud
IMMEDIATE STEPS ON FRAUD:
1. Call 1930 (Cyber Financial Helpline) — IMMEDIATELY
2. Freeze victim account by calling bank
3. Register complaint on cybercrime.gov.in
4. Visit nearest cyber crime police station
5. Email: grievance@cybercrime.gov.in
RBI GUIDELINES: Banks must reverse unauthorized transactions if reported within 3 working days (zero liability for customer if bank negligence); within 4-7 days (limited liability).""",
        "source": "Legal Framework / RBI",
        "section": "Online Financial Fraud",
        "type": "practical_guide",
        "jurisdiction": "India",
        "category": "cyber_fraud",
        "keywords": "UPI fraud, OTP fraud, online banking fraud, 1930 helpline, RBI guidelines, financial cybercrime"
    },

    {
        "text": """Cyber Defamation under Indian law.
APPLICABLE LAWS:
1. Section 499/500 IPC — Criminal Defamation (imprisonment up to 2 years + fine)
2. Section 66A IT Act — STRUCK DOWN (Shreya Singhal case 2015)
3. Civil defamation — Tort law claim for damages (no specific statute)
ELEMENTS OF DEFAMATION:
1. A false statement of fact (not opinion)
2. Publication — communicated to at least one third party
3. Identification — the statement is about the plaintiff
4. Injury — damage to reputation
ONLINE DEFAMATION SPECIFICS:
- Social media posts, tweets, Facebook updates
- Blog posts and online articles
- WhatsApp messages forwarded in groups (publication to third parties)
- Reviews on platforms (Google, Zomato, etc.)
- Defamatory memes and morphed images
PROCEDURE:
Criminal: File FIR/complaint with police; Magistrate court complaint under Section 200 CrPC
Civil: File suit for damages in civil court
Injunction: Can seek interim injunction for removal of defamatory content
Platform Complaints: Report to social media platform for removal
IMPORTANT: Truth is an absolute defence to defamation under Section 499 IPC Exception 1.""",
        "source": "IT Act / IPC",
        "section": "Cyber Defamation",
        "type": "practical_guide",
        "jurisdiction": "India",
        "category": "cyber_crime",
        "keywords": "cyber defamation, online reputation, Section 499 IPC, fake news, social media defamation, truth defence"
    }
]
