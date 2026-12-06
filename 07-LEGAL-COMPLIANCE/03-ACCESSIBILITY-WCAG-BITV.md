# Accessibility Compliance: WCAG 2.1 AA & BITV 2.0 Requirements

## 1. Executive Summary

**Core Requirement:** Platform serving disabled users MUST be fully accessible under:
- **WCAG 2.1 Level AA** (W3C Web Content Accessibility Guidelines 2.1, Level AA)
- **BITV 2.0** (German Barrierefreie-Informationstechnik-Verordnung / Accessible IT Ordinance)

**Legal Status:**
- BITV 2.0 is **mandatory** for all German public websites (Bundesebene, Länder, municipalities)
- SGB IX §29(3) mandates "accessible services" (interpreted as WCAG 2.1 AA minimum)
- **Non-compliance penalty:** €5,000-50,000 per violation + mandatory remediation

**Business Impact:**
- **Market Requirement:** 15% of users have disabilities; non-accessibility = lost revenue
- **Legal Requirement:** Failure to comply = BMAS audit + potential service shutdown
- **Implementation Cost:** €40K-80K for WCAG 2.1 AA certification + €15K/year maintenance
- **Competitive Advantage:** "WCAG 2.1 AA + BITV 2.0 certified" attracts disability community trust

---

## 2. WCAG 2.1 Level AA: The Four Core Principles

### 2.1 PERCEIVABLE: Content Must Be Visible/Audible

**Principle:** Users must perceive all information, regardless of disability

| Guideline | Level | Requirement | Platform Impact |
|-----------|-------|-------------|-----------------|
| **1.1 Text Alternatives** | A | All non-text content (images, icons) must have alt text | Every icon in calculator must have alt text |
| **1.2 Captions & Audio** | A, AA | Videos must have captions; audio descriptions for videos | Use screen recordings with captions for tutorials |
| **1.3 Adaptable Content** | A | Information not dependent on shape, size, visual layout | Mobile-responsive design required |
| **1.4 Distinguishable** | A, AA | Minimum 4.5:1 color contrast; resizable text | Font sizes 14px+ minimum; high contrast theme |

**Examples:**

```
WCAG 1.1 (Text Alternatives):
✓ PASS:   <img src="calculator.png" alt="Personal Budget Calculator icon - shows bar graph">
✗ FAIL:   <img src="calculator.png"> (no alt text)
         <img src="calculator.png" alt="image"> (generic alt text)

WCAG 1.3 (Adaptable):
✓ PASS:   "Budget: €2,600 (Base: €350 + Assistive Tech: €400 + ...)"
          (Information conveyed via text, not color alone)
✗ FAIL:   "Budget: [RED €2,600] [GREEN €350] [BLUE €400]"
          (Requires color perception to understand breakdown)

WCAG 1.4 (Distinguishable):
✓ PASS:   Foreground #000000 (black) on background #FFFFFF (white)
          Contrast ratio: 21:1 (exceeds 4.5:1 minimum)
✗ FAIL:   Foreground #777777 (gray) on background #888888 (lighter gray)
          Contrast ratio: 1.1:1 (fails minimum)
```

### 2.2 OPERABLE: Input/Navigation Must Be Keyboard Accessible

**Principle:** All functionality available via keyboard (no mouse required)

| Guideline | Level | Requirement | Platform Impact |
|-----------|-------|-------------|-----------------|
| **2.1 Keyboard** | A | All functionality available via keyboard | Tab navigation through calculator |
| **2.2 Enough Time** | A | No time limits on tasks (or extendable) | Personal budget form: no auto-logout within 15 min inactive |
| **2.3 Seizures** | A | No content flashing >3x/second | No animated loading spinners flashing >3Hz |
| **2.4 Navigable** | A, AA | Clear page structure; descriptive links; focus indicators | Heading hierarchy H1-H3; visible keyboard focus outline |

**Examples:**

```
WCAG 2.1 (Keyboard Access):
✓ PASS:   TAB key navigates through form fields
         ENTER key submits form
         ARROW keys navigate dropdown menus
         ESC key closes modal dialogs

✗ FAIL:   Button only clickable with mouse (no keyboard event handler)
         Dropdown menu not navigable with ARROW keys

WCAG 2.4 (Navigable - Focus Indicators):
✓ PASS:   <button style="outline: 3px solid #0066CC">Calculate Budget</button>
          (Clear blue outline when focused via TAB)

✗ FAIL:   <button style="outline: none">Calculate Budget</button>
          (No visible indication of focus; keyboard user lost)
```

### 2.3 UNDERSTANDABLE: Content Must Be Clear & Predictable

**Principle:** Text is easy to read; site operates in predictable ways

| Guideline | Level | Requirement | Platform Impact |
|-----------|-------|-------------|-----------------|
| **3.1 Readable** | A | Page language identified; difficult words explained | Use plain German (avoid jargon "Leistungsträger" → explain as "benefit provider") |
| **3.2 Predictable** | A | Navigation predictable; no unexpected changes | No auto-submitting forms; confirm before major actions |
| **3.3 Error Prevention** | A, AA | Error messages clear; reversible actions preferred | "Are you sure?" confirmation before deleting budget |

**Examples:**

```
WCAG 3.1 (Readable Language):
✓ PASS:   "Your budget of €2,600 per month will help pay for:
           • Personal assistant (€1,920)
           • Screen reader software (€300)"
         (Clear, plain language; explains jargon)

✗ FAIL:   "Die kumulative Leistungsträgerkomplexität der Eingliederungshilfefinanzierung
           präfiguriert ein Dualitätsverhältnis..."
         (Overly complex; uses undefined jargon)

WCAG 3.2 (Predictable Navigation):
✓ PASS:   "Back to Calculator" button always in same location
         Form submits only when "Submit" button clicked (not on field blur)

✗ FAIL:   "Back" button location changes on each page
         Form auto-submits when user leaves a field
```

### 2.4 ROBUST: Code Must Be Technically Sound

**Principle:** Works with assistive technologies (screen readers, speech recognition, magnifiers)

| Guideline | Level | Requirement | Platform Impact |
|-----------|-------|-------------|-----------------|
| **4.1 Compatible** | A | Valid HTML; proper ARIA labels; semantic markup | Form labels linked to inputs; buttons are <button>, not <div> |
| **4.1.2 Name/Role/Value** | A | Screen readers can determine what each element is/does | ARIA labels for custom UI components |
| **4.1.3 Status Messages** | AA | Live regions announce dynamic changes | "Budget updated: €2,700" announced when user changes input |

**Examples:**

```
WCAG 4.1.2 (Semantic HTML):
✓ PASS:   <form>
           <label for="income">Annual Income</label>
           <input type="number" id="income" name="income">
           <button type="submit">Calculate Budget</button>
          </form>
         (Screen reader: "Annual Income field, type number"
          "Calculate Budget button")

✗ FAIL:   <div class="form-container">
           Annual Income:
           <input type="text" name="income">
           <span class="btn" onclick="submit()">Go</span>
          </div>
         (No labels; screen reader: "type text"
          "span Go" (not recognized as button))

WCAG 4.1.3 (Live Regions):
✓ PASS:   <div role="status" aria-live="polite" aria-atomic="true">
            <p id="budget-result">Budget: €2,700/month</p>
           </div>
         (When budget changes, screen reader announces: "Budget: €2,700/month")

✗ FAIL:   <div id="budget-result">Budget: €2,700/month</div>
         (Change to budget not announced; screen reader user misses update)
```

---

## 3. BITV 2.0: German Mandatory Accessibility Standard

### 3.1 BITV 2.0 Requirements (Barrierefreiheit Verordnung)

**Legal Status:**
- Applies to: All German public sector websites (Bund, Länder, municipalities, public companies)
- Applies to: Some private platforms (if receiving government funding or operating public service)
- Status for d-tech: **Mandatory if receiving SGB IX funding/contract from BMAS**

**Penalty for Non-Compliance:**
- Private platforms: €5,000-50,000 per violation (can be recurring)
- Public platforms: Mandatory remediation + reputational damage

**BITV 2.0 Compliance Levels:**

```
BITV 2.0 specifies 3 levels (similar to WCAG):

Level 1 (Basic):        WCAG 2.1 Level A minimum
Level 2 (Standard):     WCAG 2.1 Level AA + BITV-specific requirements
Level 3 (Advanced):     WCAG 2.1 Level AAA + enhanced requirements

d-tech Target: LEVEL 2 (WCAG 2.1 AA + BITV 2.0 requirements)
```

### 3.2 BITV 2.0-Specific Requirements Beyond WCAG 2.1 AA

| Requirement | WCAG Equivalent | BITV Addition | Platform Impact |
|-------------|-----------------|----------------|-----------------|
| **German Language** | No WCAG equiv. | Full German translation required (Länder versions OK) | All Länder-specific content in German |
| **Legal Process Info** | No WCAG equiv. | Clear explanation of SGB IX appeal process accessible | AI Rights Consultant must be BITV-compliant |
| **Contact Information** | No WCAG equiv. | Leistungsträger contact details fully accessible | Leistungsträger list in accessible table format |
| **Form Accessibility** | WCAG 3.3 | Required error messages + recovery options | "€2,600 budget exceeds regional maximum of €2,400" with correction link |
| **Assistive Tech Support** | WCAG 4.1 | Platform must support common screen readers (JAWS, NVDA, VoiceOver) | Test with JAWS + NVDA quarterly |

**Examples - BITV 2.0 German-Specific:**

```
BITV 2.0 Requirement: Appeal Information in Accessible German

NOT Acceptable (too complex):
  "Gem. SGB IX §57-61 können Sie gegen die Entscheidung der
   Leistungsträger innerhalb von 30 Tagen Widerspruch einreichen.
   Dies erfordert die Einreichung eines schriftlichen Antrags
   bei der zuständigen Behörde mit Begründung..."

ACCEPTABLE (plain German):
  "Sie sind nicht einverstanden? Sie können Einspruch erheben!
  
  Schritt 1: Kontaktieren Sie Ihre Leistungsträger (Amt)
  Schritt 2: Sagen Sie, warum Sie anderer Meinung sind
  Schritt 3: Sie haben 30 Tage Zeit
  Schritt 4: Kostenlose juristische Hilfe verfügbar (Anwaltsberatung)"
  [Each step with phone number, email, link]
```

---

## 4. Specific Accessibility Requirements for Each Module

### 4.1 Module 1: Personal Budget Calculator

**Critical Accessibility Features:**

```
INPUT FIELDS:
├─ Diagnosis selection: Dropdown with ARIA labels
│  ✓ JAWS reads: "Diagnosis, combobox, blind currently selected, press down arrow to open"
│  ✓ Tab navigation works
│  ✓ ARROW keys navigate options
│  ✗ NOT: Image-only buttons without alt text

CALCULATION OUTPUT:
├─ Budget breakdown table
│  ✓ Proper <table> with <th> (column headers)
│  ✓ Row headers: "Base Allowance", "Assistive Tech", "Personal Assistant", etc.
│  ✓ Live region updates: When user changes disability type, announcement:
│      "Budget recalculated: €2,800 (increase of €200)"
│  ✗ NOT: Image of table without alt text
│  ✗ NOT: Static display without announcement

REGIONAL VARIATION:
├─ Postal code input triggers Länder change
│  ✓ Clear label: "Postal Code (determines your regional budget)"
│  ✓ Validation: "Valid German postal codes: 01000-99999"
│  ✓ Error recovery: "Invalid postal code. Example: 10115 (Berlin)"
│  ✗ NOT: Silent failure (user doesn't know why budget changed)

LEGAL LANGUAGE:
├─ §29 SGB IX explanation
│  ✓ Plain German: "You have a legal right to this budget under German law (SGB IX §29)"
│  ✓ Link to full §29 text (accessible PDF + HTML)
│  ✗ NOT: Legal jargon without explanation
```

### 4.2 Module 2: Job Carving AI

**Critical Accessibility Features:**

```
JOB LISTING INTERFACE:
├─ Job description parsing
│  ✓ Clear heading: "Job Opportunity: (Title)"
│  ✓ Carving suggestions in accessible format:
│      "50% of this job can be performed remotely (solves commute barrier)"
│      "Monday-Friday 9am-12pm shift (accommodates medical appointments)"
│  ✓ Tab navigation through suggestions
│  ✓ Screen reader announces: "Suggestion 1 of 3: Remote work reduces commute"

EMPLOYER COORDINATION:
├─ Contact form
│  ✓ Clear labels: "Company Name", "HR Contact Name", "Phone", "Email"
│  ✓ Required fields marked (*) + described in aria-required
│  ✓ Error messages: "Email address invalid. Example: hr@company.com"
│  ✗ NOT: Generic "Error" with no detail

RECOMMENDATION RATIONALE:
├─ "Why I recommended this job" section
│  ✓ Clear explanation: "This job matches your profile because:
│      1. Remote work available (reduces transport barrier)
│      2. Flexible hours (accommodates medical appointments)
│      3. Similar to previous role (Webentwicklung)
│      Confidence: 78%"
│  ✗ NOT: Opaque algorithm output
```

### 4.3 Module 3: AI Rights Consultant (Appeal Support)

**Critical Accessibility Features:**

```
APPEAL PROCESS EXPLANATION:
├─ Step-by-step walkthrough
│  ✓ Clear heading for each step: "Step 1: Understand Your Appeal Rights"
│  ✓ Plain language German
│  ✓ Each step has: Title, Explanation (100-200 words), Required action, Timeline
│  ✓ Links to: Legal text (SGB IX §57-58), Contact info, Free lawyer directory

LEGAL DOCUMENT GENERATION:
├─ Appeal letter template
│  ✓ Downloadable as: Accessible PDF (tagged, searchable), HTML, plain text
│  ✓ Font size: Minimum 14px
│  ✓ Contrast: 7:1 (exceeds 4.5:1 minimum)
│  ✗ NOT: Image PDF (not searchable by screen readers)

CONVERSATIONAL INTERFACE:
├─ Chatbot interaction
│  ✓ Text transcript always available (not audio-only)
│  ✓ Buttons clearly labeled: "Yes", "No", "Tell Me More", "Skip Question"
│  ✓ Screen reader announces: "Chat message from AI: Your appeal deadline is 30 days"
│  ✓ No time limits on responses (user can read at own pace)
│  ✗ NOT: Automatic timeout (forces quick responses)
```

### 4.4 Module 4: Assistant Marketplace

**Critical Accessibility Features:**

```
ASSISTANT LISTING:
├─ Profile cards
│  ✓ Clear information hierarchy:
│      Name (H3)
│      Qualifications (bulleted list)
│      Availability (table: Days/Times)
│      Contact (phone, email, link)
│  ✓ Photo of assistant (alt text): "Maria, personal assistant, 5 years experience"
│  ✓ Star ratings in accessible format: "4.8 out of 5 stars, based on 24 reviews"
│  ✗ NOT: Stars as image without numeric value

REVIEW SECTION:
├─ User reviews
│  ✓ Each review has structure:
│      Reviewer name + date
│      Rating (number, not stars only)
│      Review text (clear, accessible language)
│      Concerns/Issues (if any, clearly stated)
│  ✓ Sort options: "By rating", "By date", "By relevance"
│  ✓ Keyboard navigation through reviews

FILTERING/SEARCH:
├─ Advanced search
│  ✓ Clear checkboxes:
│      Specializations: "Personal care", "Job coaching", "Sign language"
│      Availability: "Morning (6am-12pm)", "Afternoon (12-6pm)", "Evening"
│      Experience: "0-1 years", "1-5 years", "5+ years"
│  ✓ Results dynamically update with aria-live announcement:
│      "Showing 3 assistants matching criteria"
│  ✗ NOT: Image-based filters
```

### 4.5 Module 5: Workplace Accommodation Planner

**Critical Accessibility Features:**

```
WORKPLACE ASSESSMENT QUESTIONNAIRE:
├─ Conditional form logic
│  ✓ Clear progression: "Question 1 of 8"
│  ✓ Dynamic content: "Based on your answer (mobility impairment), next question:"
│  ✓ Instructions: "You can skip to relevant questions using the navigation menu"
│  ✓ Tab navigation: Move between questions
│  ✗ NOT: Automatic form submission (user controls pace)

ACCOMMODATION RECOMMENDATIONS:
├─ Personalized suggestions
│  ✓ Clear categorization:
│      "Physical Accommodations" (desk setup, accessibility, parking)
│      "Technology Support" (software, hardware, training)
│      "Work Arrangement" (hours, location, duties)
│  ✓ Each recommendation includes:
│      Description (plain German)
│      Cost estimate (€300-5,000)
│      Supplier links (accessible)
│      Employer email template (downloadable, accessible)
│  ✓ Impact statement: "This accommodation will reduce pain by estimated 40%"

BUDGET ALIGNMENT:
├─ Comparison to available budget
│  ✓ Table format:
│      Item | Cost | Budget | Status
│      Ergonomic desk | €1,200 | €2,000 | ✓ Covered
│      Standing desk converter | €350 | €2,000 | ✓ Covered
│      Chair | €600 | €2,000 | ✓ Covered
│  ✓ Summary: "Total: €2,150 of €2,000 budget. Need additional approval or equipment reduction."
```

---

## 5. Accessibility Testing & Certification

### 5.1 Testing Checklist

**Manual Testing (Weekly):**

```
KEYBOARD NAVIGATION:
├─ [ ] Tab through entire platform - all interactive elements reachable
├─ [ ] ENTER key activates buttons and links
├─ [ ] ARROW keys navigate dropdown menus + radio buttons
├─ [ ] ESC closes modal dialogs
├─ [ ] Tab order logical (top-to-bottom, left-to-right)

SCREEN READER TESTING:
├─ [ ] Test with JAWS (Windows) - most common for German users
├─ [ ] Test with NVDA (Windows/Linux) - free, open-source
├─ [ ] Test with VoiceOver (macOS) - Safari
├─ [ ] Verify: All form labels announced + error messages clear

COLOR & CONTRAST:
├─ [ ] WebAIM Contrast Checker: Minimum 4.5:1 for normal text, 3:1 for large text
├─ [ ] High contrast mode: Test with Windows High Contrast mode enabled
├─ [ ] Color not only indicator: Don't rely on "Red = error" alone

TEXT & LANGUAGE:
├─ [ ] Font size: Minimum 14px + readable fonts (sans-serif preferred)
├─ [ ] Text can be resized: 200% zoom without horizontal scrolling
├─ [ ] German spelling: Check with spell-checker (Rechtschreibung korrekt)
├─ [ ] Plain language: Flesch-Kincaid reading level Grade 8 or lower
```

**Automated Testing (Continuous):**

```
TOOLS:
├─ axe DevTools (Chrome/Firefox) - automated WCAG scan
├─ WAVE (WebAIM) - visual feedback on accessibility issues
├─ Lighthouse (Chrome DevTools) - accessibility audit
├─ Deque axe Pro - commercial accessibility testing

INTEGRATION:
├─ CI/CD pipeline: Run automated tests on every code commit
├─ Fail build if: Critical accessibility violations found
├─ Report: Weekly accessibility score (0-100%)
```

### 5.2 External Certification

**Recommended Process:**

```
1. INTERNAL TESTING (Month 1-2)
   ├─ Implement WCAG 2.1 AA compliance
   ├─ Run automated testing weekly
   ├─ Manual screen reader testing with JAWS + NVDA
   ├─ Internal audit checklist
   └─ Cost: €20K (developer time + tools)

2. BETA TESTING WITH USERS (Month 2-3)
   ├─ Recruit 10-15 users with disabilities
   ├─ Blind/low vision: 3-4 users (test screen reader compatibility)
   ├─ Deaf/hard of hearing: 2-3 users (test captions, visual design)
   ├─ Mobility impairment: 2-3 users (test keyboard navigation)
   ├─ Cognitive disability: 2-3 users (test language clarity)
   ├─ Collect feedback on usability + accessibility gaps
   └─ Cost: €10K (incentives + user research)

3. THIRD-PARTY AUDIT (Month 3-4)
   ├─ Hire certified accessibility auditor (German BITV expert)
   ├─ Full WCAG 2.1 AA + BITV 2.0 compliance audit
   ├─ Identify remaining issues + remediation timeline
   ├─ Provide remediation recommendations
   ├─ Retest after fixes
   └─ Cost: €15K (external auditor)

4. CERTIFICATION (Month 4)
   ├─ Obtain BITV 2.0 Conformance Certificate
   ├─ Publish: "WCAG 2.1 AA + BITV 2.0 Certified" badge
   ├─ Post accessibility statement (required by BITV 2.0 §2(2))
   └─ Cost: €5K (certification + documentation)

TOTAL COST: €50K
TIMELINE: 4 months before public launch
```

### 5.3 Accessibility Statement (Required by BITV 2.0)

**Must Include:**

```
Erklärung zur Barrierefreiheit

Diese Website verfolgt das Ziel, digital zugänglich zu sein und dem 
Standard WCAG 2.1 Level AA sowie der Verordnung zur Schaffung barrierefreier 
Informationstechnik nach dem Behindertengleichstellungsgesetz (BITV 2.0) 
zu entsprechen.

Diese Webseite ist mit den folgenden Standards konform:
✓ WCAG 2.1 Level AA (W3C Web Content Accessibility Guidelines)
✓ BITV 2.0 (Barrierefreie-Informationstechnik-Verordnung)

Barrierfreiheit wird durch folgende Maßnahmen gewährleistet:
├─ Tastaturnavigation unterstützt
├─ Bildschirmlesegeräte kompatibel (JAWS, NVDA, VoiceOver)
├─ Farben mit ausreichendem Kontrast (mindestens 4,5:1)
├─ Vergrößerbare Schriftgröße (bis zu 200%)
├─ Einfache deutsche Sprache (Niveau A2)
├─ Regelmäßige Tests mit Nutzern mit Behinderungen

Bekannte Barrieren:
├─ [List any areas not yet fully compliant + planned remediation date]

Beschwerde und Kontakt:
├─ Haben Sie Probleme mit Barrierefreiheit?
├─ Kontaktieren Sie: accessibility@d-tech.de
├─ Telefon: +49-30-XXXX-XXXX
├─ Leichte Sprache: [Link to simplified version]
└─ Deutsche Gebärdensprache: [Link to DGS video]
```

---

## 6. Specific Accessibility Requirements for Disability Types

### 6.1 For Blind & Low Vision Users

**Minimum Requirements:**

```
SCREEN READER OPTIMIZATION:
├─ Alt text for ALL images + icons (descriptive, not generic)
├─ Proper semantic HTML (headings, lists, links)
├─ ARIA labels for custom components (buttons, tabs, modals)
├─ Form labels associated with inputs (<label for="id"> required)
├─ Live regions (aria-live="polite") for dynamic content updates

TEXT FORMATTING:
├─ Minimum 14px font size (WCAG AA recommendation)
├─ High contrast: 4.5:1 for normal text, 3:1 for large text
├─ Sans-serif fonts (Helvetica, Arial, DejaVu Sans preferred)
├─ Line spacing: 1.5x normal minimum
├─ Justified text NOT recommended (harder to read with magnification)

NAVIGATION:
├─ "Skip to main content" link (high priority)
├─ Logical tab order (top-to-bottom, left-to-right)
├─ Keyboard-accessible menus (ARROW keys, ENTER, ESC)
├─ Avoid image maps (use HTML <map> + <area> + alt text)

TESTING:
├─ JAWS (Windows) - test with latest version
├─ NVDA (Windows/Linux) - free screen reader
├─ VoiceOver (Mac/iOS) - Safari browser
├─ Report: "Screen reader tested: JAWS 2024, NVDA 2024, VoiceOver"
```

### 6.2 For Deaf & Hard of Hearing Users

**Minimum Requirements:**

```
AUDIO & VIDEO CONTENT:
├─ ALL videos MUST have captions (German language required)
├─ Captions must be: Synchronized + complete (not just key phrases)
├─ Audio descriptions for important audio content
├─ Transcript available for all multimedia (downloadable, plain text)

VISUAL DESIGN:
├─ Don't rely on sound alone (alerts, notifications must be visual)
├─ Color contrast: 4.5:1 minimum
├─ Clear visual hierarchy (font size, weight, spacing)
├─ Avoid flashing/animated content (can be disorienting)

COMMUNICATION:
├─ Email + phone + text options (don't assume voice calls)
├─ Chat support (text-based, not audio)
├─ Video interviews: Include captioning + German sign language (DGS) option

TESTING:
├─ User test with Deaf users (native DGS speakers preferred)
├─ Verify: Captions accurate + synchronized
├─ Report: "Deaf user testing: 3 users, positive feedback"
```

### 6.3 For Mobility Impairment Users

**Minimum Requirements:**

```
KEYBOARD NAVIGATION:
├─ ALL interactive elements reachable via keyboard (no mouse required)
├─ Tab key traverses all interactive elements in logical order
├─ Tab order matches visual order (left-to-right, top-to-bottom)
├─ No "keyboard traps" (can always TAB away from an element)
├─ ENTER/SPACE activate buttons; ARROW keys navigate menus

INTERFACE DESIGN:
├─ Click targets: Minimum 44x44 pixels (mobile), 24x24 (desktop)
├─ Spacing between buttons: 8px minimum (prevents accidental clicks)
├─ Avoid hover-only interactions (also provide click/focus states)
├─ No drag-and-drop required (keyboard alternative provided)

PERFORMANCE:
├─ Fast load times (< 3 seconds on 4G)
├─ Smooth scrolling (no jank/stutter)
├─ Minimal animations (reduce cognitive load for users with shaking hands)

TESTING:
├─ User test with mobility-impaired users
├─ Test without mouse: Use ONLY keyboard for 1 hour
├─ Report: "Keyboard-only navigation tested: All tasks completed successfully"
```

### 6.4 For Cognitive/Neurodivergent Users

**Minimum Requirements:**

```
LANGUAGE & CONTENT:
├─ Plain German (Niveau A2: ~1,200 word vocabulary)
├─ Short paragraphs (3-4 sentences maximum)
├─ Bullet points instead of dense prose
├─ Clear headings (every section starts with descriptive H2/H3)
├─ Avoid jargon (or explain technical terms clearly)
├─ No idioms or metaphors (literal meaning only)

VISUAL DESIGN:
├─ Consistent layout (same structure on every page)
├─ Clear visual hierarchy (font size, color, spacing)
├─ Minimal visual clutter (whitespace is good)
├─ Predictable navigation (menus don't jump around)
├─ No animations (can be distracting/confusing)

INTERACTION:
├─ No time limits (or very generous: 10+ minutes)
├─ Clear error messages with solutions ("Invalid email. Example: user@example.de")
├─ Confirmation before major actions ("Delete this entry? This cannot be undone.")
├─ Help text available on every complex field
├─ Progress indicators ("Step 2 of 5")

TESTING:
├─ User test with neurodivergent users (ADHD, autism, dyslexia)
├─ Test readability with Flesch-Kincaid tool (Grade 8 or lower)
├─ Report: "Cognitive accessibility tested with 2 users; both completed tasks independently"
```

---

## 7. Compliance Checklist for Each Module

### Module 1: Personal Budget Calculator ✓

- [ ] All form fields have <label> elements (linked via id)
- [ ] Error messages clear + recovery options provided
- [ ] Budget breakdown table has proper <thead>, <tbody>, <th> elements
- [ ] Live region announces budget updates (aria-live="polite")
- [ ] Font minimum 14px; contrast 4.5:1
- [ ] Keyboard navigation: TAB, ARROW, ENTER all work
- [ ] Alt text for all icons ("Information icon", "Warning icon", etc.)
- [ ] Tested with JAWS, NVDA, VoiceOver

### Module 2: Job Carving AI ✓

- [ ] Job listing interface semantic HTML
- [ ] Carving recommendations clear + rationale explained (no "black box" AI)
- [ ] Employer contact form fully keyboard accessible
- [ ] Tab-navigable through all suggestions
- [ ] Live region announces new recommendations
- [ ] High contrast design (4.5:1 minimum)
- [ ] Tested with mobility-impaired users (keyboard-only)

### Module 3: AI Rights Consultant ✓

- [ ] Appeal process explanation in plain German (Niveau A2)
- [ ] Step-by-step walkthrough with clear headings
- [ ] Downloadable documents accessible (tagged PDF + HTML)
- [ ] Chat interface with text transcript option
- [ ] No time limits on responses
- [ ] Legal citations link to full text (accessible format)
- [ ] Tested with cognitive disability users

### Module 4: Assistant Marketplace ✓

- [ ] Assistant profiles semantic HTML
- [ ] Filtering/search fully keyboard accessible
- [ ] Star ratings provided as numbers (not images only)
- [ ] Review section sorted + navigable with keyboard
- [ ] High contrast design
- [ ] Contact information: Phone + email (not audio-only)
- [ ] Tested with low-vision users (magnification + screen reader)

### Module 5: Workplace Accommodation Planner ✓

- [ ] Questionnaire form plain German language
- [ ] Conditional logic explained ("Based on your answer...")
- [ ] Recommendations clear + cost-estimated
- [ ] Employer email templates downloadable + accessible
- [ ] Budget comparison table semantic HTML
- [ ] No animations (or easily disabled)
- [ ] Tested with neurodivergent users

---

## 8. BITV 2.0 Compliance Checklist (Mandatory for German Public Service)

**Before Public Launch:**

- [ ] Accessibility statement posted (required by BITV 2.0 §2(2))
- [ ] Feedback mechanism for accessibility issues
- [ ] Partial content list (if any components not fully accessible)
- [ ] Third-party audit completed + "WCAG 2.1 AA + BITV 2.0 Certified" badge
- [ ] German language verified (Rechtschreibung + Grammatik correct)
- [ ] Leistungsträger contact info fully accessible
- [ ] Appeal process information accessible
- [ ] No proprietary formats (PDF, Word) without accessible HTML alternative
- [ ] Annual accessibility audit scheduled

---

## 9. References & Testing Tools

**WCAG 2.1 Specification:**
- Full WCAG 2.1 Standard: https://www.w3.org/WAI/WCAG21/quickref/

**BITV 2.0 Resources:**
- German BITV 2.0 Text: https://www.gesetze-im-internet.de/bitv_2_0/
- BMAS BITV 2.0 Guidance: https://www.bmas.de/DE/Themen/Arbeit/Rehabilitation-und-Teilhabe/BITV/BITV-artikel.html

**Testing Tools (Free):**
- axe DevTools: https://www.deque.com/axe/devtools/
- WAVE: https://wave.webaim.org/
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- Lighthouse: Chrome DevTools > Audits > Accessibility
- NVDA Screen Reader: https://www.nvaccess.org/

**German Accessibility Resources:**
- Leichte Sprache (Simple German) Guide: https://www.bmas.de/leichtesprache
- DIN EN 301 549 (German Accessibility Standard): https://www.din.de/

---

## 10. Success Metrics

| Metric | Target | Method |
|--------|--------|--------|
| WCAG 2.1 AA Compliance | 100% | Automated + manual audit |
| BITV 2.0 Compliance | 100% | Third-party certification |
| Screen Reader Compatibility | 100% (JAWS, NVDA, VoiceOver) | Quarterly testing |
| Keyboard Navigation | 100% (all features) | Manual testing |
| Color Contrast | 4.5:1 minimum (all text) | WebAIM Contrast Checker |
| User Satisfaction | 4.5/5 stars (accessibility) | User testing feedback |
| Accessibility Complaints | Zero | Support ticket tracking |

**Success Outcome:**
Platform certified as WCAG 2.1 AA + BITV 2.0 compliant. 100% keyboard navigable. Zero accessibility complaints after launch. Recommended by disability advocacy organizations (Interessenverbänden).
