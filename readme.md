# Customer Support Ticket Analyzer

A Python-based system to help customer support teams manage and analyze service tickets.  
The tool streamlines ticket handling, cleans issue descriptions, and extracts actionable insights such as priority distribution, keyword trends, and sentiment indicators.

---

## 📌 Objective
Automate ticket management and analysis to:
- Improve clarity by cleaning text
- Support prioritization
- Uncover customer sentiment and recurring issues

---

## 🛠 Features
- **Ticket Management**: Add, display, search tickets (auto-increment IDs).
- **Text Cleaning**: Remove punctuation, normalize spaces, lowercase conversion, replace slang (e.g., *ok → okay*).
- **Priority Analysis**: Count tickets by High, Medium, Low.
- **Keyword Insights**: Detect sentiment words (e.g., *poor, slow, excellent*).
- **Longest Issue Detection**: Identify complex problems with lengthy descriptions.
- **Unique Word Extraction**: Display unique words across all issues.
- **Sorting**: Order tickets by priority or customer name.
- **Menu-Driven Interface**: Interactive options for all tasks.

---

## 📊 Analysis Highlights
- **Priority Distribution**: 40% of tickets are High priority → faster resolution needed.
- **Keyword Trends**:  
  - Negative: *poor, slow, not working*  
  - Positive: *excellent, helpful, great*  
  - Neutral/Mixed: *satisfied, could be better*
- **Recurring Issues**: Internet connectivity and response speed.
- **Unique Words**: 31 in sample data, showing diverse issue themes.

---

## 🚀 Getting Started
### Prerequisites
- Python 3.x

### Run
```bash
python ticket_analyzer.py
