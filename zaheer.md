# Zaheer AI — CCTV Analytics Dashboard for Restaurants
## Complete Build Prompt

---

## Product Overview

**Product Name:** Zaheer AI
**Tagline:** "Intelligent Vision for Smarter Restaurants"
**Product Type:** Standalone SaaS platform — CCTV AI analytics built specifically for restaurant chains and multi-branch food service operations.
**Purpose:** A pitch-ready, interactive demo dashboard showcasing the full capability of Zaheer AI. This must look and feel like a real, live product — not a mockup. It will be used in client-facing meetings to sell the platform.

---

## Tech Stack

- **Framework:** React 18 (single-file JSX artifact)
- **Styling:** Tailwind CSS utility classes (pre-defined classes only, no compiler)
- **Icons:** Lucide React (`import { Icon } from "lucide-react"`)
- **Charts:** Recharts (`import { LineChart, BarChart, PieChart, AreaChart, ... } from "recharts"`)
- **State Management:** React useState/useReducer hooks
- **Routing:** Internal state-based page routing (no react-router — single file artifact)
- **Export:** Default export React component with no required props

---

## Design System

### Theme: Light Corporate — Clean, Professional, Trust-Evoking

**Design Philosophy:**
- Clean, airy, and modern. Think "enterprise SaaS meets hospitality tech."
- Generous whitespace, crisp typography, subtle shadows, soft borders.
- Data-dense but never cluttered — every element earns its space.
- Avoid generic AI aesthetics (no purple gradients, no Inter font, no cookie-cutter cards).

**Color Palette (CSS Variables):**
```
--primary: #0F766E          (Deep teal — trust, safety, intelligence)
--primary-light: #14B8A6    (Teal accent — highlights, active states)
--primary-bg: #F0FDFA       (Very light teal — subtle section backgrounds)
--secondary: #1E293B        (Slate dark — headings, primary text)
--text-primary: #1E293B     (Dark slate)
--text-secondary: #64748B   (Medium gray — secondary text, labels)
--text-muted: #94A3B8       (Light gray — placeholders, timestamps)
--bg-primary: #FFFFFF       (White — main background)
--bg-secondary: #F8FAFC     (Off-white — sidebar, section fills)
--bg-card: #FFFFFF          (Card backgrounds)
--border: #E2E8F0           (Light borders)
--border-hover: #CBD5E1     (Hover border state)
--success: #10B981          (Green — compliance pass, positive metrics)
--warning: #F59E0B          (Amber — caution, moderate alerts)
--danger: #EF4444           (Red — critical alerts, violations)
--info: #3B82F6             (Blue — informational)
```

**Typography:**
- **Headings:** "DM Sans" (Google Fonts) — geometric, modern, clean. Weights: 600, 700.
- **Body/Data:** "IBM Plex Sans" (Google Fonts) — technical clarity, excellent readability. Weights: 400, 500, 600.
- **Monospace/Data Values:** "JetBrains Mono" or "IBM Plex Mono" — for numbers, IDs, timestamps.

**Spacing & Layout:**
- Sidebar: 260px fixed width, white/off-white background, subtle right border
- Content area: fluid, max-width 1400px, padding 24-32px
- Card border-radius: 12px
- Card shadow: `0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04)`
- Card hover shadow: `0 4px 12px rgba(0,0,0,0.08)`
- Grid gaps: 20-24px
- Section spacing: 28-32px vertical

**Micro-interactions:**
- Cards: subtle lift on hover (translateY -2px + shadow increase)
- Sidebar nav items: smooth left border accent on active, background highlight
- Buttons: scale(0.98) on click, smooth color transitions
- Charts: fade-in on page load
- Alert items: subtle slide-in animation
- Numbers/KPIs: optional count-up animation on load

---

## Branding

**Logo Area:** Top of sidebar — "Zaheer AI" in bold DM Sans, with a small geometric eye/lens icon in teal. Below it: "Restaurant Intelligence" in muted text.

**Favicon concept:** Stylized eye/camera lens merged with a plate/fork silhouette (describe visually, render as SVG if possible).

---

## App Structure & Navigation

### Sidebar Navigation (persistent, left side)

```
[Zaheer AI Logo]
[Branch Selector Dropdown: "Al Baik — Riyadh Main Branch ▼"]

Navigation:
━━━━━━━━━━━━━━━━
📊  Overview              (default/home)
━━━━━━━━━━━━━━━━
⚙️  Operations
🛡️  Safety & Compliance
👥  Customer Analytics
🔒  Security
━━━━━━━━━━━━━━━━
📹  Cameras & Zones
⚠️  Alerts Center
📈  Reports
⚙️  Settings
━━━━━━━━━━━━━━━━
```

**Branch Selector:** Dropdown at top of sidebar with demo branches:
- Al Baik — Riyadh Main Branch
- Al Baik — Jeddah Corniche
- Al Baik — Dammam City Center
- All Branches (aggregate view)

### Top Bar (across content area)
- Left: Page title + breadcrumb
- Center/Right: Date range picker (Today / Last 7 Days / Last 30 Days / Custom), Notification bell with badge count, User avatar with "Admin" label

---

## Page Specifications

---

### PAGE 1: Overview Dashboard (Home)

**Purpose:** At-a-glance health of the restaurant. The first thing a manager sees.

**Layout:**

**Row 1 — KPI Cards (4 cards, equal width):**

| KPI | Value | Trend | Icon |
|-----|-------|-------|------|
| Today's Footfall | 1,247 | ↑ 12% vs yesterday | Users icon |
| Current Occupancy | 73% (146/200) | Circular progress ring | Building icon |
| Active Alerts | 8 | 3 critical, 5 moderate | AlertTriangle icon |
| Compliance Score | 94.2% | ↑ 2.1% this week | ShieldCheck icon |

Each card:
- White background, subtle border, 12px radius
- Large number in primary dark color
- Small trend badge (green for up, red for down)
- Icon in teal on the right side
- Subtle hover lift effect

**Row 2 — Two columns (60/40 split):**

**Left (60%): Footfall & Occupancy Trend (Area Chart)**
- Recharts AreaChart showing hourly data for today
- Two overlaid areas: Footfall (teal) and Occupancy % (blue, secondary axis)
- X-axis: hours (6AM to 11PM)
- Smooth curves, gradient fill under the area
- Tooltip on hover showing exact values
- Mock data showing breakfast rush (8-9AM), lunch peak (12-2PM), dinner peak (7-9PM)

**Right (40%): Real-Time Alerts Feed**
- Scrollable list of recent alerts (last 10)
- Each alert card:
  - Severity dot (red/amber/green)
  - Alert title: e.g., "PPE Violation — Kitchen Zone A"
  - Timestamp: "2 min ago"
  - Camera source: "CAM-04"
  - Small thumbnail placeholder (gray box with camera icon)
- "View All Alerts →" link at bottom

**Row 3 — Two columns (50/50 split):**

**Left: Zone Activity Heatmap**
- Simplified top-down floor plan of a restaurant (SVG or styled divs)
- Zones: Entrance, Waiting Area, Dining Hall, Kitchen, Counter/POS, Restrooms, Storage
- Each zone colored by activity level (gradient: light teal → deep teal → amber for hot)
- Zone labels with current person count
- Legend: Low / Medium / High / Critical

**Right: Today's Highlights**
- 4-5 highlight cards stacked vertically:
  - "Peak hour: 12:30 PM — 189 customers"
  - "Longest queue: 14 min at 1:15 PM"
  - "3 hygiene alerts in Kitchen Zone B"
  - "Table turnover avg: 38 min (↓ 4 min vs last week)"
  - "Staff efficiency score: 87%"
- Each with an appropriate icon and a mini sparkline if possible

---

### PAGE 2: Operations

**Purpose:** Deep dive into restaurant operational efficiency.

**Section 2A — Queue Analytics**
- **Queue Length Over Time (Line Chart):** X = hours, Y = avg queue length (people). Show today vs 7-day average as two lines.
- **Current Queue Status:** Large display showing current queue: "6 people · Est. wait: 8 min"
- **Peak Queue Times (Bar Chart):** Horizontal bars for each hour showing max queue length. Highlight peak in amber/red.
- **Queue KPIs row:** Avg Wait Time (6.4 min), Max Wait Today (14 min), Customers Served (312), Abandonment Rate (3.2%)

**Section 2B — Table Management**
- **Table Turnover Time (Bar Chart):** Average turnover by table zone (Window, Center, Patio, Private). Compare current week vs previous week.
- **Seating Utilization:** Donut/ring chart showing: Occupied (65%), Available (20%), Reserved (10%), Being Cleaned (5%).
- **Table Status Grid:** Mini visual grid (like a simplified floor plan) showing ~20 tables as colored squares: 🟢 Available, 🔴 Occupied, 🟡 Reserved, ⚪ Cleaning.

**Section 2C — Staff Activity**
- **Staff Zones Heatmap:** Which zones staff are spending most time in (Kitchen, Counter, Dining, Storage).
- **Staff Efficiency KPIs:** Active Staff (12), Avg Orders/Staff/Hour (8.4), Idle Time % (11%), Kitchen-to-Table Avg (4.2 min).
- **Shift Activity Timeline:** Horizontal timeline bars showing staff activity zones over the shift.

---

### PAGE 3: Safety & Compliance

**Purpose:** Hygiene monitoring, PPE compliance, safety incidents.

**Section 3A — Compliance Score Overview**
- **Large Compliance Score Ring:** Big circular progress showing 94.2% with color (green >90, amber 70-90, red <70).
- **Score Breakdown Cards (3):** Hygiene: 96%, PPE: 91%, Safety: 95.5%. Each as a small ring chart.
- **Compliance Trend (Line Chart):** Last 30 days, daily compliance score line. Target threshold line at 90%.

**Section 3B — Hygiene Monitoring**
- **Violations Log Table:**
  | Time | Zone | Violation Type | Severity | Camera | Status |
  |------|------|---------------|----------|--------|--------|
  | 10:32 AM | Kitchen A | No gloves detected | High | CAM-04 | Unresolved |
  | 09:15 AM | Prep Area | Hairnet missing | Medium | CAM-06 | Resolved |
  | 08:48 AM | Kitchen B | Improper handwashing | High | CAM-05 | Unresolved |
  - Status badges: Resolved (green), Unresolved (red), In Review (amber)
  - Rows clickable (conceptual — can show a detail modal or expansion)

- **Violations by Type (Donut Chart):** No Gloves (35%), Hairnet Missing (25%), Handwash Violation (20%), Improper Storage (12%), Other (8%).
- **Violations by Zone (Horizontal Bar Chart):** Kitchen A (12), Kitchen B (8), Prep Area (6), Storage (3), Counter (2).

**Section 3C — PPE Compliance**
- **PPE Compliance Rate by Role (Bar Chart):** Chefs: 93%, Line Cooks: 88%, Prep Staff: 91%, Servers: 96%.
- **PPE Items Tracked:** Visual checklist icons: Gloves ✓, Hairnet ✓, Apron ✓, Mask ✓, Non-slip Shoes ✓. Each with a compliance % below.

**Section 3D — Safety Incidents**
- **Incident Timeline:** Vertical timeline of safety events today:
  - 🔴 11:45 AM — Wet floor detected near dishwash area (CAM-07)
  - 🟡 10:20 AM — Blocked fire exit (CAM-12)
  - 🟢 09:00 AM — All safety checks passed (automated morning scan)
- **Monthly Incident Summary:** Small stat cards: Total Incidents (23), Resolved Same Day (19), Avg Resolution Time (2.4 hrs), Zero-Incident Days (18/30).

---

### PAGE 4: Customer Analytics

**Purpose:** Understand customer behavior, flow, and demographics.

**Section 4A — Footfall Analytics**
- **Footfall Trend (Area Chart):** Last 7 days daily footfall with day labels. Shade weekends differently.
- **Hourly Distribution (Bar Chart):** Today's footfall by hour. Highlight peak hours.
- **Footfall KPIs:** Today (1,247), This Week (8,432), Avg Daily (1,205), vs Last Week (+8.3%).

**Section 4B — Customer Flow & Dwell Time**
- **Customer Journey Flow (Sankey-style or funnel):** Entry → Queue → Seated → Ordered → Served → Exit. Show drop-off at each stage.
  - (If Sankey is complex, use a horizontal funnel visualization)
- **Avg Dwell Time by Zone (Horizontal Bar):** Dining (34 min), Waiting Area (8 min), Counter (3 min), Entrance (1 min).
- **Dwell Time Trend (Line Chart):** Average dining dwell time over last 14 days.

**Section 4C — Peak Hour Heatmap**
- **Weekly Heatmap Grid:** 7 columns (days) × 16 rows (hours 6AM-10PM). Each cell colored by intensity. Classic heatmap visualization.
- Color scale: very light (low traffic) → deep teal (moderate) → amber (high) → red (peak).

**Section 4D — Demographics (Estimated)**
- **Age Group Distribution (Donut Chart):** Children <12 (15%), Teens 13-18 (10%), Adults 19-35 (40%), Adults 36-55 (25%), Seniors 55+ (10%).
- **Gender Split (Simple Bar or Pie):** Male (55%), Female (42%), Unknown (3%).
- **Group Size Distribution (Bar Chart):** Solo (18%), Couple (30%), Family 3-5 (35%), Large Group 6+ (17%).
- Note: Add a small disclaimer text: "Demographics are AI-estimated and approximate."

---

### PAGE 5: Security

**Purpose:** Theft prevention, after-hours monitoring, intrusion detection.

**Section 5A — Security Status**
- **Security Status Banner:** Large banner — either 🟢 "All Clear — No Active Threats" or 🔴 "Active Alert — [description]". Green gradient bg for all-clear.
- **Security KPIs:** Alerts Today (2), After-Hours Events This Week (1), Camera Uptime (99.7%), Avg Alert Response (3.2 min).

**Section 5B — Camera Monitoring Grid**
- **Camera Grid (3×4 or 4×3):** 12 camera tiles, each showing:
  - Camera name: "CAM-01 — Main Entrance"
  - Status dot: 🟢 Online / 🔴 Offline / 🟡 Alert
  - A placeholder gray rectangle with a camera/play icon (simulating feed thumbnail)
  - Zone label below
- This is a visual representation — not actual video.

**Section 5C — Intrusion & After-Hours Log**
- **Event Log Table:**
  | Date/Time | Event Type | Zone | Camera | Action Taken |
  |-----------|-----------|------|--------|-------------|
  | Mar 22, 11:42 PM | Motion Detected | Storage Room | CAM-11 | Alert sent to manager |
  | Mar 20, 2:15 AM | Door Opened | Back Entrance | CAM-09 | Security dispatched |
  | Mar 18, 12:30 AM | Perimeter Breach | Parking Area | CAM-12 | False alarm — cat |

**Section 5D — Access Control**
- **Restricted Zone Status:** Visual list of restricted zones with lock/unlock status:
  - Kitchen Cold Storage: 🔒 Locked
  - Manager Office: 🔓 Unlocked (authorized)
  - Cash Room: 🔒 Locked
  - Server Room: 🔒 Locked
- **Access Events Today:** "14 authorized entries, 0 unauthorized attempts"

---

### PAGE 6: Cameras & Zones

**Purpose:** Camera management and zone configuration overview.

- **Camera List Table:** All 12 cameras with Name, Zone, Status (Online/Offline), Resolution, Last Maintenance, AI Models Active (badge list: "Crowd", "PPE", "Queue", etc.)
- **Zone Map:** Simplified top-down restaurant layout showing labeled zones with camera positions marked as dots/icons. Each zone is a colored region. Clicking a zone (conceptual) would show its cameras and analytics.
- **AI Model Status:** Cards showing which CV models are running: Object Detection (Active ✓), Pose Estimation (Active ✓), Face Detection (Active ✓), PPE Detection (Active ✓), Crowd Counting (Active ✓), Anomaly Detection (Active ✓).

---

### PAGE 7: Alerts Center

**Purpose:** Centralized alert management.

- **Alert Filters Bar:** Filter by: Severity (All / Critical / Warning / Info), Status (All / Unresolved / Resolved), Zone (All / Kitchen / Dining / etc.), Date Range.
- **Alert Summary Cards Row:** Total Today (23), Critical (3), Warning (12), Resolved (18).
- **Alert Table (main content):**
  | # | Time | Alert Type | Zone | Severity | Camera | Status | Action |
  |---|------|-----------|------|----------|--------|--------|--------|
  | Full detailed table with 15-20 mock alert entries spanning all categories |
  - Severity shown as colored badges
  - Status as toggleable tags
  - Action column: "View" / "Resolve" / "Dismiss" buttons (visual only)

---

### PAGE 8: Reports

**Purpose:** Exportable reports and historical analytics.

- **Quick Reports Cards:** Pre-built report templates:
  - Daily Operations Summary
  - Weekly Compliance Report
  - Monthly Customer Analytics
  - Security Incident Log
  - Custom Report Builder
  Each card with icon, description, "Generate →" button.
- **Scheduled Reports Section:** Table showing scheduled reports with Name, Frequency (Daily/Weekly/Monthly), Recipients (email), Last Generated, Status (Active/Paused).
- **Recent Reports List:** Last 5 generated reports with download icons.

---

### PAGE 9: Settings

**Purpose:** System configuration.

- **Tabs within Settings:** General, Notifications, Users & Roles, Integrations, Billing.
- **General Tab (default):**
  - Restaurant Name, Branch Name, Address, Timezone, Operating Hours fields (read-only display for demo)
- **Notifications Tab:**
  - Toggle switches for: Email Alerts, SMS Alerts, Push Notifications, WhatsApp Alerts
  - Severity threshold selector: Notify on Critical Only / Warning & Above / All
- **Users & Roles Tab:**
  - User table: Name, Email, Role (Admin/Manager/Viewer), Last Active, Status
  - 5 mock users
- **Integrations Tab:**
  - Integration cards: POS System (Connected ✓), WhatsApp Business (Connected ✓), Slack (Not Connected), Email SMTP (Connected ✓), ERP System (Not Connected)

---

## Mock Data Guidelines

All data should be realistic for a busy Saudi restaurant (like Al Baik or similar QSR/casual dining chain):
- Peak hours: 12-2 PM (lunch) and 7-9 PM (dinner), with Fridays being busiest
- Footfall: 1,000-1,500 daily for a busy branch
- Typical occupancy: 200 seats
- Staff: 15-20 per shift
- Queue times: 3-15 min depending on rush
- Table turnover: 25-45 min
- Compliance should generally be high (90%+) to look positive in demo
- Use realistic Saudi/Arabic names for staff in any user tables
- Timestamps should use today's date and be in Saudi time context
- Currency if needed: SAR

---

## Technical Requirements

1. **Single file React component** with default export
2. **No external dependencies** beyond: React hooks, Recharts, Lucide React, Tailwind CSS
3. **State-based routing** — sidebar nav items switch an `activePage` state
4. **Responsive considerations:** Optimize for 1280px+ desktop screens (primary demo context). Sidebar collapses gracefully if needed.
5. **No localStorage/sessionStorage** — all state in React useState
6. **All data is hardcoded mock data** — no API calls
7. **Smooth transitions** between pages (fade or slide)
8. **Import Google Fonts** via `<style>` tag in component: DM Sans and IBM Plex Sans

---

## Quality Checklist

- [ ] Every page is navigable from the sidebar
- [ ] Branch selector dropdown works and shows branch name change
- [ ] Date range selector is present (visual, can be functional or display-only)
- [ ] All charts render with realistic mock data and proper labels/legends
- [ ] Alert severity colors are consistent across all pages
- [ ] KPI cards have trend indicators (up/down arrows with color)
- [ ] Tables have proper headers, alignment, and zebra striping
- [ ] Compliance score ring chart animates or displays prominently
- [ ] Camera grid shows 12 cameras with status indicators
- [ ] Zone heatmap renders with color gradients
- [ ] The dashboard looks like a REAL product, not a prototype
- [ ] No purple gradients, no Inter font, no generic AI aesthetics
- [ ] Typography hierarchy is clear: page title > section title > card title > body > caption
- [ ] Consistent spacing, padding, and border radius throughout
- [ ] Hover states on all interactive elements (cards, buttons, nav items)

---

## Summary

Build a complete, multi-page Zaheer AI dashboard as a single React (JSX) artifact. It should be a polished, production-looking CCTV AI analytics platform for restaurant chains. Light corporate theme, teal accent palette, clean typography (DM Sans + IBM Plex Sans), all 9 pages fully built with realistic mock data. The goal is to walk into a client meeting, open this dashboard, and have them believe it's a live product.