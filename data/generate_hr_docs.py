import os
import random

# Seed for reproducibility
random.seed(42)

COMPANY_NAMES = ["AetherCorp", "Vortex Labs", "Apex Solutions", "Quantum HR", "NovaTech"]
company = random.choice(COMPANY_NAMES)
domain = company.lower().replace(" ", "") + ".com"
hr_email = f"hr@{domain}"
compliance_email = f"compliance@{domain}"
finance_email = f"finance@{domain}"

def word_count(text):
    return len(text.split())

def generate_leave_policy():
    title = f"# {company} Comprehensive Employee Leave and Absence Policy"
    
    metadata = f"""
**Document ID:** HR-POL-001  
**Version:** 4.2  
**Effective Date:** January 1, 2026  
**Owner:** Human Resources Department ({hr_email})  
**Applicability:** All Full-Time and Part-Time Employees  
"""

    purpose = f"""
## 1. Purpose and Scope
The purpose of this document is to establish clear, fair, and consistent guidelines regarding employee leave and absences at {company}. We believe that a healthy work-life balance is crucial to the well-being and productivity of our team members. This policy applies to all global personnel, subject to local statutory adjustments where applicable.
"""

    details = f"""
## 2. Categories of Leave

### 2.1 Annual Paid Time Off (PTO)
All full-time employees accrue PTO monthly, totaling **22 days** per calendar year. Part-time employees accrue PTO on a pro-rata basis. PTO is intended for rest, relaxation, personal business, and family time.
* **Accrual Cap:** A maximum of 5 unused PTO days may be carried over into the next calendar year. Any additional accrued, unused PTO beyond this cap will be forfeited on December 31st.
* **Request Timeline:** PTO requests of three (3) consecutive days or more must be submitted at least two weeks in advance.

### 2.2 Sick and Medical Leave
{company} provides up to **10 paid sick days** per year for employee illness, medical appointments, or to care for an immediate family member.
* **Documentation:** A certified medical note is required for sick leave exceeding three (3) consecutive business days.
* **Mental Health Days:** Up to 2 sick days per year may be used as "Mental Health Days" without requiring medical documentation.

### 2.3 Parental and Family Expansion Leave
We support growing families with up to **12 weeks of fully paid Parental Leave** for birth, adoption, or foster placement of a child.
* **Eligibility:** Employees are eligible after 180 days of continuous employment.
* **Scheduling:** This leave must be taken within the first 12 months following the qualifying event and can be taken continuously or in blocks with approval.

### 2.4 Bereavement Leave
Employees are eligible for up to **3 consecutive days** of paid leave in the event of the death of an immediate family member (spouse, child, parent, sibling). For extended relatives, up to 1 days of paid leave is provided.
"""

    procedures = f"""
## 3. Request and Approval Procedure
All leave requests, excluding emergency sick leave, must be submitted through the {company} HR Portal.
1. **Submission:** The employee submits a request specifying the leave category and dates.
2. **Manager Review:** The direct manager reviews the request based on team coverage and project deadlines. Managers are expected to respond within three (3) business days.
3. **HR Validation:** Once approved by the manager, HR logs the absence for payroll administration.
"""

    unpaid_leave = f"""
## 4. Unpaid Leave of Absence and Sabbaticals
Under special circumstances, employees may request an unpaid leave of absence or a sabbatical. 
* **Sabbatical eligibility:** Employees with five (5) or more years of continuous service may apply for a partially paid sabbatical of up to 6 weeks.
* **Approval:** Unpaid leaves require written sign-off from both the Department Head and the VP of HR.
"""

    faq_section = f"""
## 5. Frequently Asked Questions (FAQ)
* **Q: Can I use PTO before it is accrued?**  
  *A: Under special circumstances and with VP of HR approval, employees may go into a negative PTO balance of up to 5 days.*
* **Q: What happens to my PTO when I resign?**  
  *A: Unused accrued PTO will be paid out on your final paycheck, subject to local state and country laws.*
"""

    doc = "\n\n".join([title, metadata, purpose, details, procedures, unpaid_leave, faq_section])
    return doc

def generate_code_of_conduct():
    title = f"# {company} Global Code of Conduct and Professional Standards"
    
    metadata = f"""
**Document ID:** HR-POL-002  
**Version:** 5.0  
**Effective Date:** March 15, 2026  
**Owner:** Compliance Committee ({compliance_email})  
**Applicability:** All Employees, Contractors, and Directors  
"""

    intro = f"""
## 1. Our Core Values
At {company}, we are committed to maintaining the highest standards of integrity, professional behavior, and ethical conduct. Our reputation is built on the trust we establish with our clients, partners, and the public. This Code of Conduct outlines the expectations we have for anyone representing our organization.
"""

    standards = f"""
## 2. Professional Standards and Workplace Conduct

### 2.1 Diversity and Inclusion
We strive to create a diverse and inclusive environment where everyone is treated with respect and dignity. Discrimination or harassment based on race, color, religion, sex, sexual orientation, gender identity, national origin, age, disability, or genetic information is strictly prohibited.
* **Reporting:** Any acts of discrimination should be reported immediately to HR or the anonymous compliance hotline.

### 2.2 Anti-Harassment and Bullying
{company} maintains a zero-tolerance policy for harassment, including sexual harassment, physical or verbal abuse, intimidation, and bullying.
* **Harassment Definition:** Any unwelcome conduct that creates an intimidating, hostile, or offensive work environment.
* **Investigation:** HR will conduct a prompt, thorough, and confidential investigation into all complaints.

### 2.3 Conflicts of Interest
Employees must avoid any interest, influence, or relationship that conflicts, or appears to conflict, with the best interests of {company}.
* **Examples:** Holding a financial interest in a competitor, supplier, or client; engaging in outside employment that interferes with company duties; hiring or promoting family members directly (nepotism).
* **Disclosure:** All potential conflicts must be disclosed in writing to the Compliance Office.
"""

    confidentiality = f"""
## 3. Protection of Assets and Information

### 3.1 Confidentiality and Proprietary Information
Employees have access to proprietary information, trade secrets, client lists, and intellectual property. Safeguarding this data is a condition of employment.
* **Data Security:** Always use secure networks and approved software. Never share passwords or leave sensitive physical documents unattended.
* **Post-Employment:** The duty to protect confidential information continues even after employment with {company} ends.

### 3.2 Proper Use of Company Property
Company assets—including computers, mobile devices, software, office supplies, and facilities—are provided for business use. 
* **Personal Use:** Incidental personal use is permitted, provided it does not interfere with productivity or violate security protocols.
"""

    reporting = f"""
## 4. Reporting Misconduct and Whistleblower Protection
We encourage an open-door policy where employees feel safe speaking up. If you witness or suspect unethical behavior, fraud, or violations of this Code:
1. Speak with your direct manager.
2. Contact the Compliance Committee directly via `{compliance_email}`.
3. Submit an anonymous report through the Compliance Web Portal.

* **No Retaliation:** {company} strictly prohibits retaliation of any kind against an employee who reports a concern in good faith.
"""

    doc = "\n\n".join([title, metadata, intro, standards, confidentiality, reporting])
    return doc

def generate_expense_policy():
    title = f"# {company} Employee Expense Reimbursement Policy"
    
    metadata = f"""
**Document ID:** FIN-POL-003  
**Version:** 3.1  
**Effective Date:** February 1, 2026  
**Owner:** Finance and Treasury ({finance_email})  
**Applicability:** All Active Employees  
"""

    overview = f"""
## 1. Policy Overview and Scope
This policy outlines the rules, limits, and approval processes for business-related expenses incurred by employees on behalf of {company}. The goal is to ensure fair reimbursement for legitimate business expenses while maintaining strict financial controls and regulatory compliance.
"""

    guidelines = f"""
## 2. Reimbursable Expense Guidelines

### 2.1 Travel Expenses
All business travel must be pre-approved by the employee’s Department Head.
* **Airfare:** Employees must book economy class for all flights under six (6) hours. Business class is permitted only for flights exceeding six hours with executive approval.
* **Lodging:** Standard hotel rooms should be booked. The maximum allowable nightly rate is **$250** in standard metropolitan areas, and up to **$400** in high-cost cities (e.g., New York, London, Tokyo).
* **Ground Transportation:** Public transit, ride-sharing (standard/eco options), and rental cars (compact or mid-size) are fully reimbursable.

### 2.2 Meals and Entertainment
We reimburse reasonable costs for meals during business travel or when hosting clients.
* **Daily Per Diem:** A daily meal allowance of up to **$85** is permitted, including tips.
* **Client Entertainment:** Must have a clear business purpose and be attended by a client representative. Detailed receipts outlining all attendees and business topics discussed must be provided.

### 2.3 Home Office and Technology
With remote work, certain home office expenses are reimbursable.
* **Internet Stipend:** Up to **$75 per month** for high-speed home internet.
* **Equipment:** A one-time stipend of up to **$400** for ergonomic chairs, desks, or external monitors, subject to manager pre-approval.
"""

    non_reimbursable = f"""
## 3. Non-Reimbursable Expenses
The following expenses will not be reimbursed under any circumstances:
* Fines, parking tickets, or traffic violations.
* Personal travel expenses, companion travel, or family member expenses.
* Alcoholic beverages outside of client entertainment contexts.
* Personal care, clothing, or grooming products.
* Membership dues for gyms, clubs, or personal services.
"""

    submission = f"""
## 4. Submission and Approval Workflow
All expense claims must be submitted electronically through our expense management platform.
1. **Timing:** Claims must be submitted within thirty (30) days of incurring the expense.
2. **Receipts:** Itemized receipts are mandatory for all expenses exceeding **$25.00**. Credit card statements are not accepted as valid receipts.
3. **Approvals:** Claims are routed to the direct manager first, and then to Finance for auditing and processing.
4. **Payout:** Approved reimbursements are paid out via direct deposit on the next bi-weekly payroll cycle.
"""

    doc = "\n\n".join([title, metadata, overview, guidelines, non_reimbursable, submission])
    return doc

def generate_performance_policy():
    title = f"# {company} Performance Review and Growth Framework"
    
    metadata = f"""
**Document ID:** HR-POL-004  
**Version:** 2.4  
**Effective Date:** January 15, 2026  
**Owner:** Talent Management & HR ({hr_email})  
**Applicability:** All Permanent Employees  
"""

    philosophy = f"""
## 1. Performance Philosophy
At {company}, performance management is not a once-a-year administrative exercise. It is a continuous, transparent cycle of alignment, coaching, feedback, and growth. We believe in setting ambitious goals, providing honest and constructive guidance, and celebrating achievements.
"""

    cycle = f"""
## 2. The Annual Performance Cycle

### 2.1 Quarter-Start Goal Setting (OKR/KPI)
At the beginning of each calendar quarter, employees collaborate with their managers to define Objectives and Key Results (OKRs) or Key Performance Indicators (KPIs). These goals must align directly with department objectives and broader organizational targets.
* **SMART Criteria:** All goals must be Specific, Measurable, Achievable, Relevant, and Time-bound.

### 2.2 Mid-Year Checkpoint
A formal mid-year review takes place in July. This is a conversational checkpoint designed to:
* Assess progress against established goals.
* Re-align goals if business priorities have changed.
* Provide early course correction and development support.

### 2.3 Year-End Evaluation
The comprehensive annual performance review takes place in December and January. It consists of three components:
1. **Self-Evaluation:** The employee reflects on their achievements, challenges, and growth areas.
2. **Peer Feedback:** {company} uses a 360-degree feedback system where employees receive input from 2-3 peers or cross-functional partners.
3. **Manager Evaluation:** The manager provides a summary evaluation based on goal delivery, adherence to company values, and professional competencies.
"""

    ratings = f"""
## 3. Rating Scale and Competency Matrix
We utilize a 5-point rating scale to assess overall performance:
1. **Unsatisfactory (1):** Does not meet baseline expectations. Immediate improvement plan required.
2. **Needs Development (2):** Inconsistently meets expectations. Requires coaching and closer monitoring.
3. **Meets Expectations (3):** Solid performer who consistently meets and occasionally exceeds goals.
4. **Exceeds Expectations (4):** High performer who regularly delivers above target and exhibits leadership.
5. **Outstanding (5):** Exceptional leader who drives significant business impact and sets a standard for excellence.
"""

    pip = f"""
## 4. Performance Improvement Plans (PIP)
When an employee’s performance consistently falls below standards, a formal Performance Improvement Plan (PIP) may be initiated.
* **Duration:** PIPs typically run for 60 calendar days.
* **Content:** The PIP outlines specific areas of deficiency, concrete objectives for improvement, support resources, and weekly review meetings.
* **Consequences:** Failure to meet PIP targets within the designated timeframe may lead to employment termination.
"""

    doc = "\n\n".join([title, metadata, philosophy, cycle, ratings, pip])
    return doc

def generate_remote_work_policy():
    title = f"# {company} Remote and Hybrid Work Policy"
    
    metadata = f"""
**Document ID:** HR-POL-005  
**Version:** 3.0  
**Effective Date:** April 1, 2026  
**Owner:** Operations and HR ({hr_email})  
**Applicability:** All Office-Based Roles  
"""

    context = f"""
## 1. Policy Context and Definitions
{company} recognizes that modern work patterns are evolving. We support flexible work arrangements that balance individual needs with team collaboration, operational efficiency, and client service.
* **Hybrid Model:** Employees work a split schedule: 3 days remote, 2 days in-office.
* **Fully Remote Model:** Employees work entirely from a home office or approved offsite location.
* **Office-Bound Model:** Roles that require physical presence work primarily on-site.
"""

    eligibility = f"""
## 2. Eligibility and Approval Process
Not all positions are suitable for remote work. Eligibility is determined by job function, performance history, and team dependencies.
* **Performance Standard:** Employees requesting remote work must maintain a performance rating of "Meets Expectations" or higher.
* **Application:** Employees submit a remote work proposal outlining their schedule, workspace setup, and communication plan. Final approval lies with the VP of HR.
"""

    expectations = f"""
## 3. Remote Work Expectations and Guidelines

### 3.1 Working Hours and Core Collaboration Hours
Remote employees are expected to maintain their standard working hours. To facilitate collaboration, {company} establishes **Core Collaboration Hours** from **10:00 AM to 3:00 PM EST**. All employees, regardless of location, should be available during these times.
* **Responsiveness:** Remote employees must respond to slack messages and emails within a reasonable timeframe (e.g., 2 hours during active working hours).

### 3.2 Professional Work Environment
Employees must ensure that their home workspace is quiet, free from significant distractions, and has high-speed, reliable internet.
* **Video Meetings:** Video cameras should be turned on during team meetings and client calls, unless bandwidth limitations prevent it. A professional background is required.

### 3.3 Security and Confidentiality
Working remotely increases data security risks. All remote employees must adhere to the following:
* **VPN Usage:** Secure connection to the company VPN is mandatory for accessing internal databases.
* **Physical Security:** Lock computer screens when stepping away. Secure physical printouts containing sensitive information.
* **Public Wi-Fi:** Under no circumstances should public, unsecured Wi-Fi networks be used without VPN encryption.
"""

    equipment = f"""
## 4. Equipment and Expense Reimbursement
{company} provides standard computing equipment, including a laptop, mouse, keyboard, and security hardware.
* **Stipend:** See the [Expense Policy](file:///c:/Users/jagadheep%20reddy/Desktop/HR-Platform/workforce-intelligence-platform/data/raw/policies/expense_policy.md) (FIN-POL-003) for details on home office equipment reimbursement and internet stipends.
* **Maintenance:** Employees are responsible for keeping equipment safe. Issues should be logged with the IT helpdesk immediately.
"""

    doc = "\n\n".join([title, metadata, context, eligibility, expectations, equipment])
    return doc

def generate_onboarding_checklist():
    title = f"# {company} New Hire Onboarding and Integration Checklist"
    
    metadata = f"""
**Document ID:** HR-POL-006  
**Version:** 2.1  
**Effective Date:** May 1, 2026  
**Owner:** Employee Experience Team ({hr_email})  
**Applicability:** New Hires and Hiring Managers  
"""

    intro = f"""
## 1. Welcome to the Team!
Welcome to {company}. Our onboarding program is designed to integrate new team members smoothly, equipping you with the tools, knowledge, and relationships needed for long-term success. This checklist covers tasks from your first day through your 90-day milestone.
"""

    milestones = f"""
## 2. Onboarding Milestones

### Phase 1: Pre-onboarding (Before Day 1)
* [x] Signed Offer Letter and employment contract.
* [ ] Submission of tax forms, direct deposit details, and emergency contact info.
* [ ] IT setups: laptop dispatched, company accounts created.
* [ ] Onboarding Buddy assigned by Hiring Manager.

### Phase 2: Week 1 - Orientation and Setup
* **Day 1:** HR paperwork validation, IT hardware setup, and introductory call with your manager and buddy.
* **Day 2:** Access provisioning for slack, email, and internal wikis. Complete security awareness training.
* **Day 3:** Virtual team introduction and overview of the team's current quarterly OKRs.
* **Day 4-5:** Read the [Code of Conduct](file:///c:/Users/jagadheep%20reddy/Desktop/HR-Platform/workforce-intelligence-platform/data/raw/policies/code_of_conduct.md) and [Leave Policy](file:///c:/Users/jagadheep%20reddy/Desktop/HR-Platform/workforce-intelligence-platform/data/raw/policies/leave_policy.md). Meet with cross-functional partners.

### Phase 3: First 30 Days - Getting Up to Speed
* [ ] Complete all module-specific job training.
* [ ] Understand your specific role KPIs and goals.
* [ ] Schedule 1-on-1 meetings with your manager (weekly).
* [ ] Schedule introductory calls with key stakeholders.
* [ ] Deliver your first minor task or contribution.

### Phase 4: Day 60 - Independent Execution
* [ ] Take ownership of core tasks and handle routine assignments independently.
* [ ] Provide feedback to HR on the onboarding experience via the Day 60 survey.
* [ ] Review goals with manager and refine key deliverables.

### Phase 5: Day 90 - Integration Complete
* [ ] Complete the probationary period review.
* [ ] Set goals for the upcoming quarter.
* [ ] Document key learnings and identify areas for future skill development.
"""

    buddy = f"""
## 3. The Onboarding Buddy Program
To support your transition, you will be paired with an experienced peer (an "Onboarding Buddy") from another team. 
* **Buddy Role:** Answer informal questions, introduce you to colleagues, and guide you through the office culture.
* **Meeting Cadence:** You are encouraged to meet with your buddy weekly for lunch, coffee, or virtual chats during your first month.
"""

    doc = "\n\n".join([title, metadata, intro, milestones, buddy])
    return doc

def generate_compliance_policy():
    title = f"# {company} Corporate Compliance and Legal Guidelines"
    
    metadata = f"""
**Document ID:** COMP-POL-007  
**Version:** 4.1  
**Effective Date:** June 1, 2026  
**Owner:** Legal and Compliance Office ({compliance_email})  
**Applicability:** All Staff, Executive Officers, and Contractors  
"""

    scope = f"""
## 1. Compliance Charter and Objectives
Operating ethically and in compliance with all applicable laws is non-negotiable at {company}. This document outlines our corporate compliance framework, focusing on anti-bribery, data privacy, insider trading, and trade compliance.
"""

    topics = f"""
## 2. Core Compliance Areas

### 2.1 Anti-Bribery and Corruption (FCPA)
{company} has a zero-tolerance policy towards bribery, extortion, kickbacks, and corruption. 
* **Prohibited Actions:** No employee may offer, promise, give, or authorize any financial or other advantage to a public official or private business partner to influence a decision.
* **Gifts and Hospitality:** Promotional items of nominal value (under **$50**) are permitted. Any gift exceeding this value must be declared and approved by the Compliance Office.

### 2.2 Data Privacy and Security (GDPR/CCPA)
We collect, process, and store personal data belonging to clients, candidates, and employees. Safeguarding this data is critical.
* **Consent:** Personal data must only be collected with explicit consent and for specific, lawful purposes.
* **Security:** Use encryption, complex passwords, and secure databases. Immediately report any suspected data breaches to the security operations center.
* **Data Subject Rights:** Promptly escalate any requests for data deletion or access to the Privacy Officer.

### 2.3 Insider Trading and Securities
Employees may occasionally have access to material, non-public information (MNPI) about {company} or public companies we partner with.
* **Trading Restrictions:** Trading securities while in possession of MNPI is illegal and strictly prohibited.
* **Tipping:** Disclosing MNPI to family members or others ("tipping") is also illegal and subject to severe civil and criminal penalties.
"""

    audits = f"""
## 3. Auditing, Monitoring, and Investigations
The Compliance Office conducts regular audits of financial statements, expense claims, data logs, and business practices.
* **Cooperation:** All employees must cooperate fully and honestly with compliance audits and investigations.
* **Consequences of Non-Compliance:** Violations of this policy will lead to disciplinary actions, up to and including termination, and referral to civil or criminal law enforcement agencies.
"""

    doc = "\n\n".join([title, metadata, scope, topics, audits])
    return doc

def generate_compensation_policy():
    title = f"# {company} Employee Compensation and Benefits Policy"
    
    metadata = f"""
**Document ID:** HR-POL-008  
**Version:** 3.2  
**Effective Date:** July 1, 2026  
**Owner:** Total Rewards & Compensation Team ({hr_email})  
**Applicability:** All Active Employees  
"""

    philosophy = f"""
## 1. Total Rewards Philosophy
At {company}, we are committed to providing a competitive, transparent, and equitable compensation and benefits package. We aim to attract, motivate, and retain top talent by aligning rewards with individual achievements, company performance, and market benchmarks.
"""

    structure = f"""
## 2. Compensation Structure

### 2.1 Base Salary
Base salary is determined by the market rate for the role, the candidate's experience, geographic location, and internal equity.
* **Market Benchmarking:** We review salary bands annually against industry surveys (e.g., Radford) to ensure market competitiveness.
* **Salary Reviews:** Performance-linked salary reviews occur annually as part of the [Performance Review](file:///c:/Users/jagadheep%20reddy/Desktop/HR-Platform/workforce-intelligence-platform/data/raw/policies/performance_policy.md) process.

### 2.2 Variable Incentive Compensation (Bonus / Commission)
Eligible roles may receive variable compensation based on individual and company targets.
* **Annual Bonus:** Calculated based on company EBITDA performance and individual OKR achievements.
* **Sales Commissions:** Governed by separate sales incentive plans detailing quotas, commission rates, and accelerators.

### 2.3 Equity Incentives (Stock Options / RSUs)
High-performing and key personnel may be granted equity awards in the form of Stock Options or Restricted Stock Units (RSUs) to align their interests with long-term shareholder value.
* **Vesting Schedule:** Standard grants vest over four (4) years, with a one-year cliff (25% vesting on the first anniversary, followed by monthly or quarterly vesting).
"""

    benefits = f"""
## 3. Health, Wellness, and Retirement Benefits

### 3.1 Medical, Dental, and Vision Insurance
We offer comprehensive health insurance options for employees and their eligible dependents. Plans include Health Savings Accounts (HSAs) with employer matching, Preferred Provider Organizations (PPOs), and Health Maintenance Organizations (HMOs).

### 3.2 Retirement Savings Plan (401k / Pension)
We provide a 401(k) retirement plan with an employer match.
* **Company Match:** {company} matches **100% of the first 3%** of employee contributions, and **50% of the next 2%** of contributions (up to 4% total match).
* **Vesting:** All employer matching contributions are immediately 100% vested.
"""

    doc = "\n\n".join([title, metadata, philosophy, structure, benefits])
    return doc

POLICIES = {
    "leave_policy.md": generate_leave_policy,
    "code_of_conduct.md": generate_code_of_conduct,
    "expense_policy.md": generate_expense_policy,
    "performance_policy.md": generate_performance_policy,
    "remote_work_policy.md": generate_remote_work_policy,
    "onboarding_checklist.md": generate_onboarding_checklist,
    "compliance_policy.md": generate_compliance_policy,
    "compensation_policy.md": generate_compensation_policy
}

def main():
    output_dir = os.path.join(os.path.dirname(__file__), "raw", "policies")
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Generating clean HR policies for {company}...")
    print(f"Output directory: {output_dir}")
    
    for filename, generator in POLICIES.items():
        filepath = os.path.join(output_dir, filename)
        content = generator()
        
        words = word_count(content)
        print(f"Generating {filename} ({words} words)...")
        
        # Write to file without padding or random filler text
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
            
    print("Clean HR Document generation complete!")

if __name__ == "__main__":
    main()
