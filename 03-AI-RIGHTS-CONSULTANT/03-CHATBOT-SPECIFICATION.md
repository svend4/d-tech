# AI Rights Consultant - Chatbot Specification

## 1. Chatbot Architecture

```
┌─────────────────┐
│   User Input    │ "I got denied a personal budget"
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│   Natural Language Understanding │ Intent: "appeal_case_assessment"
│   (NLU)                         │ Entities: benefit=personal_budget
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│   Intent Router                 │ Route: "case_analysis"
└────────┬────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│   Case Analysis Module                   │
├──────────────────────────────────────────┤
│ ├─ Appeal Strategy Selector              │
│ ├─ Precedent Matcher (1,000+ cases)      │
│ ├─ Deadline Tracker                      │
│ └─ Legal Argument Generator              │
└────────┬─────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│   Natural Language Generation   │ Generate response with:
│   (NLG)                         │ - Strategy recommendation
└────────┬────────────────────────┘ - Win probability
         │                          - Case precedents
         ▼                          - Next steps
┌─────────────────┐
│   User Response │ "Here's what I found..."
└─────────────────┘
```

## 2. Conversation State Machine

```
State: INITIAL
├─ User: "I need help with an appeal"
├─ Bot: Greeting + "Tell me about your situation"
└─ Next State: CASE_COLLECTION

State: CASE_COLLECTION
├─ Bot asks 5-10 questions:
│  ├─ What benefit was denied?
│  ├─ When was it denied?
│  ├─ Why did they deny it?
│  ├─ Do you have medical evidence?
│  ├─ Have you worked with a lawyer?
│  └─ [Follow-up questions based on answers]
├─ User: [Provides information]
└─ Next State: EVIDENCE_UPLOAD

State: EVIDENCE_UPLOAD
├─ Bot: "Let's gather evidence"
├─ Checklist:
│  ├─ [ ] Upload denial letter (PDF)
│  ├─ [ ] Upload medical reports
│  ├─ [ ] Link Job Carving report (if applicable)
│  ├─ [ ] Provide doctor contact info
│  └─ [ ] Upload prior approvals (optional)
├─ User: [Uploads files]
└─ Next State: STRATEGY_RECOMMENDATION

State: STRATEGY_RECOMMENDATION
├─ Bot: Runs Case Analysis algorithms
├─ Output:
│  ├─ Recommended strategy (factual error, procedural, etc.)
│  ├─ Win probability (60-78%)
│  ├─ Similar precedents (top 5)
│  ├─ Estimated timeline (120-150 days)
│  └─ Confidence score
├─ User: "Should I proceed?"
└─ Next State: LETTER_DRAFTING (if Yes) or CLARIFICATION (if No)

State: CLARIFICATION
├─ Bot: "Let me gather more information..."
├─ Additional questions based on initial assessment
└─ Back to STRATEGY_RECOMMENDATION

State: LETTER_DRAFTING
├─ Bot: "Now I'll draft your appeal letter"
├─ Uses templates + user's specific facts
├─ Generates: 3-5 page legal letter with:
│  ├─ Factual background
│  ├─ Legal arguments
│  ├─ Citations to law & precedent
│  ├─ Requested remedy
│  └─ Evidence references
└─ Next State: LETTER_REVIEW

State: LETTER_REVIEW
├─ User: Reviews generated letter
├─ Options:
│  ├─ "Looks good, submit it"
│  ├─ "Let me edit this section"
│  ├─ "I want to add more details"
│  └─ "I'm not ready yet"
├─ User: [Edits or confirms]
└─ Next State: SUBMISSION (if confirmed) or SAVE (if not ready)

State: SUBMISSION
├─ Bot: "Here's how to submit"
├─ Instructions:
│  ├─ Print letter + sign
│  ├─ Gather evidence
│  ├─ Mail via Einschreiben (registered mail)
│  └─ Save postal receipt
├─ Bot: "Have you submitted?"
├─ User: "Yes" / "No"
└─ Next State: TRACKING (if submitted) or SAVE (if not ready)

State: TRACKING
├─ Bot: Sets up deadline reminders
├─ Tracking:
│  ├─ Appeal submitted date: [Date]
│  ├─ Response expected by: [Date + 90 days]
│  ├─ Reminders set for: [Key dates]
│  └─ Next escalation options if no response
├─ User: "Let me know when to follow up"
└─ Next State: WAITING

State: WAITING
├─ Bot: Checks in periodically
├─ Reminders at:
│  ├─ Day 7: "Follow up with postal service"
│  ├─ Day 30: "Appeal should be processed soon"
│  ├─ Day 90: "Response expected by now"
│  ├─ Day 100: "If no response, we can escalate"
│  └─ Day 120: "Time to file administrative court appeal"
└─ Transition to RESPONSE_RECEIVED or ESCALATION

State: RESPONSE_RECEIVED
├─ User: "I got the response!"
├─ Bot: "Let me help you understand it"
├─ If APPROVED:
│  ├─ Congratulations! 🎉
│  ├─ Show: Benefit amount, effective date, back-payment
│  └─ Next steps: Verify payment, use benefit
├─ If DENIED:
│  ├─ "I'm sorry. Let me explain the reasoning"
│  ├─ Analyze: Why appeal failed?
│  ├─ Suggest: Escalate to administrative court (§ 58)?
│  └─ Next steps: Court appeal or accept
└─ End State (or ESCALATION if continuing)

State: ESCALATION
├─ Bot: "Administrative court appeal (§ 58)"
├─ New 30-day deadline for court appeal
├─ Process is similar but:
│  ├─ More formal legal pleading required
│  ├─ Recommend consulting with lawyer
│  ├─ Legal aid available (Prozesskostenhilfe)
│  └─ Higher success rate (70%+ for strong cases)
└─ Similar workflow to initial appeal
```

## 3. Sample Conversation Transcript

```
Bot: "Welcome to d-tech AI Rights Consultant! I help people appeal 
     disability benefit denials. 👋

This conversation should take about 15-20 minutes. Ready to start?"

User: "Yes, I want to appeal a personal budget denial"

Bot: "Great! I found 10 successful appeals for personal budget denials. 
     Let me understand your situation.

Question 1 of 8:
When did you receive the denial letter?"

User: "December 1, 2024"

Bot: "⏰ That's good timing. You have until December 31 to file your appeal 
     (25 days remaining). Let me mark this down.

Question 2:
What reason did they give for denying your personal budget?"

User: "They said it's too expensive"

Bot: "That's a common reason - and usually not a valid ground for denial. 
     Good news: I found 7 similar cases where this reason was overturned.

Question 3:
How much did you request in your personal budget?"

User: "€2,000 per month for assistive technology"

Bot: "€2,000/month is well within typical ranges (I see approvals 
     up to €3,500/month). This strengthens your appeal.

Question 4:
Do you have medical evidence of your disability?"

User: "Yes, I have reports from my doctor"

Bot: "Excellent! That's crucial. Can you upload them or describe 
     what disability/condition the reports confirm?"

User: "I have a report from Dr. Schmidt dated November 2024 confirming 
     total blindness and need for JAWS screen reader"

Bot: "Perfect! That's very strong evidence. Medical reports + 
     specific tech (JAWS = €900/year) = clear economic necessity.

Question 5:
Have you used d-tech's Job Carving AI to show that this benefit 
enables work for you?"

User: "No, should I?"

Bot: "YES! This would be very powerful evidence. Job Carving AI shows 
     specific jobs you CAN do with the assistive tech (JAWS). 
     This proves benefit is essential for employment.

Would you like me to pause while you:
1) Try Job Carving AI (10 min), or
2) Continue the appeal without it?"

User: "Let's continue. I'll try Job Carving later."

Bot: "Noted. Question 6:
Do you have any prior approvals for similar benefits 
(from same authority or similar case)?"

User: "No, this is my first request"

Bot: "Okay. That's slightly weaker than precedent, but we have 
     many similar cases in our database.

Question 7:
What is your employment status?"

User: "I'm unemployed but want to work. This benefit would let me 
     buy screen reader software for job searching"

Bot: "🎯 VERY STRONG - This shows economic necessity + work intent. 
     I found Case #235 (similar situation, blind jobseeker, 
     approved for JAWS) - you have 85% chance of success.

CASE ANALYSIS COMPLETE ✅

Based on your answers, here's my assessment:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RECOMMENDED STRATEGY: Factual Error Appeal
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Estimated Win Probability: 78%
Estimated Timeline: 4-6 months
Case Complexity: Low (straightforward)

Why this strategy:
✅ Leistungsträger claimed benefit 'too expensive'
✅ But €2,000/month is standard for blindness + assistive tech
✅ Medical evidence proves JAWS necessary
✅ 7 similar cases won with identical argument

Similar Precedents (I found these cases):

1️⃣ Case: M.B. vs. Regionalstelle Berlin (2023)
   Situation: Blind, requested €1,800/month for assistive tech
   Leistungsträger: Same authority that denied you
   Outcome: ✅ APPROVED
   Principle: "Cost-benefit shows approval is economical"

2️⃣ Case: T.K. vs. Bundesagentur für Arbeit (2024)
   Situation: Unemployed, needed JAWS to job search
   Outcome: ✅ APPROVED
   Principle: "Assistive tech enables work = economic necessity"

3️⃣ Case: L.S. vs. Krankenkasse (2023)
   Situation: Total blindness, refused screen reader budget
   Outcome: ✅ APPROVED
   Principle: "Medical diagnosis confirms necessity"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

What do you want to do next?

[✅ Draft Appeal Letter]  [❌ No, Get More Info]  [⏸️ Save & Continue Later]"

User: "[✅ Draft Appeal Letter]"

Bot: "Excellent! To write the strongest letter, let me gather a bit 
     more information.

Question 8 (Optional):
Do you have any quotes for JAWS software cost? 
(This helps show it's not an arbitrary amount)"

User: "JAWS is about €900 per year"

Bot: "Perfect - that's accurate. Now I'll draft your letter...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✍️  DRAFTING YOUR APPEAL LETTER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[Generating personalized legal letter...]

✅ Letter drafted! Here's what I included:

📌 KEY SECTIONS:

1️⃣ BACKGROUND (Your situation)
   - Total blindness (confirmed by Dr. Schmidt, Nov 2024)
   - Unemployed, seeking work
   - Requested €2,000/month personal budget for assistive tech
   - Specifically need JAWS screen reader (€900/year)

2️⃣ FACTUAL CORRECTION (Why denial was wrong)
   - Denial claims budget is "too expensive"
   - But €2,000/month is standard for blindness + assistive tech
   - Medical diagnosis proves necessity
   - 7 similar cases approve this exact benefit

3️⃣ LEGAL ARGUMENT
   - § 102 SGB IX: Personal budgets "shall be granted" if economically necessary
   - Cost test: €2,000/month benefit << €2,500/month unemployment
   - Approval is cost-effective

4️⃣ PRECEDENTS CITED
   - Case M.B. (2023): Similar situation, APPROVED
   - Case T.K. (2024): Unemployed + assistive tech, APPROVED
   - Case L.S. (2023): Blindness + screen reader, APPROVED

5️⃣ REQUESTED REMEDY
   - Approve personal budget of €2,000/month effective [date]
   - Or provisional benefit (§ 183) if further review needed

📄 Full letter is 4 pages (see below)

Would you like to:
[📖 Read Full Letter]  [✏️ Edit Any Section]  [➡️ Submit Now]"

User: "[📖 Read Full Letter]"

Bot: [Shows full letter...]

User: "This looks great! How do I submit it?"

Bot: "Here's your submission guide:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📮 HOW TO SUBMIT YOUR APPEAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STEP 1: PRINT & SIGN
├─ [ ] Download letter (PDF)
├─ [ ] Print on paper
├─ [ ] Sign by hand
└─ Time: 5 minutes

STEP 2: GATHER EVIDENCE
├─ [ ] Original denial letter (you should have this)
├─ [ ] Medical report from Dr. Schmidt
├─ [ ] JAWS pricing (quote or website printout)
└─ Time: 10 minutes

STEP 3: MAIL TO LEISTUNGSTRÄGER
├─ Recipient: Regionalstelle für Berufsförderung Berlin
├─ Address: Nürnberger Str. 119, 10787 Berlin
├─ Method: 📮 Einschreiben (registered mail with return receipt)
├─ Cost: €4-8 at any post office
└─ Time: 15 minutes (including post office visit)

STEP 4: SAVE PROOF
├─ [ ] Keep postal receipt (receipt with confirmation of delivery)
├─ This proves you submitted on time!
└─ Time: 1 minute

📋 CHECKLIST
├─ [ ] Letter printed & signed
├─ [ ] Medical report attached
├─ [ ] Cost quote included
├─ [ ] Sent via Einschreiben
├─ [ ] Receipt saved

TIMELINE
├─ Due: December 31, 2024 (25 days from now)
├─ Leistungsträger must respond: By March 31, 2025 (90 days)
├─ If approved: Celebrate! 🎉 Back-payment expected
├─ If denied: We'll help you escalate to court (§ 58)

Ready to submit?"

User: "Yes, I'm going to mail it today"

Bot: "Perfect! 🎉 

I'm setting up reminders for you:

📅 REMINDER SCHEDULE
├─ TODAY: You submit (save postal receipt!)
├─ Day 7: Check if postal confirmation received
├─ Day 30: Leistungsträger should start processing
├─ Day 90: Response DUE by this date
├─ Day 100: If no response, escalate to court
└─ Day 120: Last day to file court appeal

I'll send you email reminders at key dates.

✅ Have you submitted the appeal via Einschreiben?"

User: "Yes, submitted today!"

Bot: "Fantastic! 🎉 I've recorded:
├─ Submission Date: December 10, 2024
├─ Sent to: Regionalstelle für Berufsförderung Berlin
├─ Expected Response: March 10, 2025
└─ Next Reminder: December 20 (after postal confirmation)

You should receive postal confirmation within 3-5 days. 
When you do, reply with confirmation photo and I'll update your tracker.

In the meantime, is there anything else I can help with?

[✅ I have other questions]  
[➡️ I'm done for now]"

User: "[➡️ I'm done for now]"

Bot: "Great work! 👏 

Your appeal is filed and I'll track the deadlines for you.

Summary of your case:
├─ Benefit: Personal Budget €2,000/month
├─ Strategy: Factual Error Appeal
├─ Win Probability: 78%
├─ Leistungsträger: Regionalstelle Berlin
├─ Timeline: 4-6 months to resolution

Next steps:
1. Expect postal confirmation within 5 days
2. I'll send reminders at key dates
3. When response arrives, tell me and I'll help interpret it

Good luck! 🍀

Message me anytime:
├─ [💬 Check Appeal Status]
├─ [📞 Contact Support]
├─ [📚 Learn More About Appeals]
└─ [➡️ Start New Appeal]"
```

## 4. Natural Language Understanding (NLU)

```python
class IntentRecognizer:
    """
    Understand user intent and extract entities
    """
    
    INTENTS = {
        "appeal_case_assessment": "User wants help assessing/analyzing their appeal",
        "letter_drafting": "User wants AI to draft appeal letter",
        "strategy_recommendation": "User wants advice on best appeal approach",
        "deadline_check": "User wants to know appeal deadline status",
        "evidence_upload": "User wants to upload documents",
        "letter_review": "User reviewing generated letter, may edit",
        "submission_help": "User needs help submitting appeal",
        "response_interpretation": "User got response from Leistungsträger, wants help understanding",
        "escalation_to_court": "User wants to escalate to administrative court",
        "small_talk": "General conversation",
    }
    
    def recognize(self, user_message: str) -> dict:
        """
        Determine user intent and extract entities
        """
        
        # Lowercase for processing
        msg = user_message.lower()
        
        # Detect intent using keyword matching + NLP
        intent_scores = {}
        
        for intent, description in self.INTENTS.items():
            score = self._score_intent(msg, intent)
            intent_scores[intent] = score
        
        # Select highest-scoring intent
        best_intent = max(intent_scores, key=intent_scores.get)
        confidence = intent_scores[best_intent]
        
        # Extract entities (if present)
        entities = self._extract_entities(msg)
        
        return {
            "intent": best_intent,
            "confidence": confidence,
            "entities": entities,
        }
    
    def _score_intent(self, message: str, intent: str) -> float:
        """
        Score likelihood of this intent
        """
        
        keyword_map = {
            "appeal_case_assessment": ["appeal", "denied", "denial", "refused", "rejected", "help with"],
            "letter_drafting": ["draft", "write", "letter", "create appeal"],
            "strategy_recommendation": ["strategy", "how should", "best approach", "which"],
            "deadline_check": ["deadline", "when due", "how much time", "days left"],
            "evidence_upload": ["upload", "attach", "documents", "submit"],
            "letter_review": ["looks good", "edit", "change", "modify", "looks right"],
            "submission_help": ["submit", "send", "mail", "how do i"],
            "response_interpretation": ["got response", "got reply", "approved", "denied appeal", "what does"],
            "escalation_to_court": ["court", "escalate", "next step after appeal", "§ 58"],
        }
        
        keywords = keyword_map.get(intent, [])
        
        # Count keyword matches
        matches = sum(1 for kw in keywords if kw in message)
        
        # Normalize score (0 to 1)
        score = min(matches / max(len(keywords), 1), 1.0)
        
        return score
    
    def _extract_entities(self, message: str) -> dict:
        """
        Extract named entities (dates, amounts, etc.)
        """
        
        entities = {}
        
        # Extract date mentions ("December 1", "12/1/2024", "1 month ago")
        date_patterns = [
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',  # 12/01/2024
            r'(January|February|...|December)\s+\d{1,2}',  # December 1
        ]
        dates = []
        for pattern in date_patterns:
            matches = re.findall(pattern, message, re.IGNORECASE)
            dates.extend(matches)
        if dates:
            entities["dates"] = dates
        
        # Extract currency amounts ("€2,000", "$200", "2000 euro")
        amount_patterns = [
            r'€\s*(\d+(?:,\d{3})*)',  # €2,000
            r'(\d+(?:,\d{3})*)\s*euro',  # 2000 euro
        ]
        amounts = []
        for pattern in amount_patterns:
            matches = re.findall(pattern, message, re.IGNORECASE)
            amounts.extend(matches)
        if amounts:
            entities["amounts"] = amounts
        
        # Extract disability types
        disabilities = []
        for disability in ["blind", "deaf", "wheelchair", "autism", "dyslexia"]:
            if disability in message:
                disabilities.append(disability)
        if disabilities:
            entities["disabilities"] = disabilities
        
        # Extract benefit types
        benefits = []
        for benefit in ["personal budget", "assistive technology", "job coaching", "accommodation"]:
            if benefit.lower() in message:
                benefits.append(benefit)
        if benefits:
            entities["benefits"] = benefits
        
        return entities
```

---

**Version:** 1.0  
**Last Updated:** December 2024  
**Status:** Approved for Implementation

