# Data refresh log

Newest first. Each daily refresh adds an entry (see `tools/REFRESH.md`).

## 2026-12-28 — weekly data refresh
**Changed**
- Exchange rates (27 Dec, mid-market): ¥1 = A$0.229 (was 0.231; Pexx 0.2285, ixigo/currency.wiki 0.2295),
  HK$1 = A$0.196 (was 0.198; Pluang 0.1955, currency.wiki 0.1956), MOP 1 = A$0.190 (HK$ ÷ 1.03).
- Bailong Elevator: ¥65 one way (was ¥72 — that is the Tianzi Mountain cableway's fare). National Forest Park
  4-day pass shown as "~¥225–240" (guides quote ¥225–240; no official page found) (zhangjiajieguide,
  chinasurvivalkit, zhangjiajiechinatour, chinadiscovery).
- Hongchangxing halal hotpot: address 288 Guangxi Rd N, near People's Square (City News Service Feb 2026, listing).

**Checked, unchanged**
- Visa-free entry for Australians: 30 days, to 31 Dec 2028 — no newer change found. Smartraveller China: no
  December update found (latest dated Aug 2026: "high degree of caution"; Gyirong County, Tibet restricted).
- Hotels (item 6, carried over): Guo Ji Yi Yuan (48 Wangfujing), Hanting Jiujiang Rd, Holiday Inn Express Chengdu
  Tianfu Square (52 Jindun Rd) all still listed and taking bookings.
- Halal (item 7, carried over): Donglaishun Wangfujing still certified halal (HalalSpy Mar 2026, Zabihah).
- Intercity (item 8, carried over): Beijing–Shanghai fastest 4 h 18 min, 2nd class ~¥553–673; Guangzhou South–
  West Kowloon 44–50 min, ¥185–215; Zhangjiajie West–Chengdu East fastest ~4 h; TurboJET HK$194/212, night HK$242
  (since 25 Apr 2026) — all match.

**Not verified / skipped**
- Other halal places and mosques, the Gary Executive Apartment (Shenzhen) and Hilton Garden Inn (Zhangjiajie),
  climate (9) and ratings (10) not re-checked this run — next run should start with these.
- Places other than those above: no new price checks this week.

## 2026-12-21 — weekly data refresh
**Changed**
- Exchange rates (Wise mid-market, 20 Dec; Pluang/ixigo agree within 0.001): ¥1 = A$0.231 (was 0.227),
  HK$1 = A$0.198 (was 0.193; Wise 0.1976, exchange-rates.org 0.1986), MOP 1 = A$0.192 (HK$ ÷ 1.03).
- Sydney flights: Shenzhen Airlines' Sydney–Shenzhen nonstop did start on 14 Dec 2026 (~9 h, 4 a week, rising to
  5 a week from 5 Jan 2027) — wording changed from "starts" to "has flown since" (people.cn, Shenzhen govt, CAPA).
- Tianmen Mountain: the whole main cableway closed on 13 Oct 2026 for renovation (upper section since 6 Nov 2025),
  no reopening date; only Line C runs (Mountain Gate, express cableway both ways). Ticket ¥288 (¥285 + ¥3
  insurance, since Nov 2025); sales 07:30–16:00, last entry 16:00. Cost, getting-there text, description and tip
  updated (chinafantasytravel, zhangjiajietravelchina, babagoeschina, discoveryzhangjiajie). Operator notice
  (29 Sep 2026) only seen quoted second-hand.

**Checked, unchanged**
- Visa-free entry for Australians: 30 days per entry, to 31 Dec 2028 (Time Out, news24, boutiquechina) — the
  scheduled task's prompt still says "2026"; the planner says 2028 (correct).
- 240-hour transit: 57 countries, 65 ports (Shanghai govt, Aug 2026) — matches.
- China online arrival card (s.nia.gov.cn, free, also NIA 12367 app / mini programs) — link and wording unchanged.
- Australia Travel Declaration: pilot now Brisbane, Sydney, Melbourne; Perth and Adelaide before end 2026; all
  airports by end 2027; paper IPC still used without an invitation — wording unchanged.
- Alipay/WeChat Pay: no fee up to ¥200, 3% above (Wise, CKGSB, RealChinaTrip) — unchanged.
- Peak Tram HK$116 return / HK$82 single (official, since 29 Dec 2025); Panda Base ¥55 (official);
  Shanghai Tower ~¥180 — unchanged.

**Not verified / left as is**
- National Forest Park 4-day pass (¥225 in the planner; guides say ¥227 or ¥240) and Bailong Elevator (¥72 one way
  in the planner; most guides say ¥65) — sources disagree, no official page found; left for next run.
- Forbidden City / Mutianyu: no official 2026 price found in this run — unchanged.
- Skipped this run (next run should start with these): hotels (item 6), halal food & mosques (7), intercity
  routes and fares (8), climate (9), ratings (10).

## 2026-12-20 — back to yesterday's version (owner's choice)
- The owner asked for the PDF download as it was yesterday and to set aside the last two hours' changes.
  app.js, index.html, china-trip-planner.html and tools/build.py are now identical to b73fbc4 (19 Dec 2026):
  screen-layout PDF, print layout as before (shrink-to-fit pages), no build stamp. The page-maker (pvPages),
  the print-notes filter and the build stamp from today are gone; the entries below record what was tried.

## 2026-12-20 — Download PDF reverted to the screen-layout PDF (owner's choice)
- makePDF, buildPdfView and quietRow restored exactly as in b73fbc4 (the full planner page — all tabs, stacked day
  cards, typed notes — drawn onto A4), with all #pdfView / .pdf-lines styles. Checked: identical code, same page
  count (65) and identical pages against b73fbc4 for the owner's plan.
- Kept: the print layout's page-maker (pvPages: each section/day on a new page, continued pages), saved copies'
  print/PDF, and the build stamp that refreshes a stale cached app.js.

## 2026-12-20 — stale cached code on the claude.ai page
- A browser that kept the previous app.js in its cache ran the old screen-capture PDF against the new page (whose
  PDF styles had been removed), giving a desktop-width screenshot cut off at the right of A4.
- Build stamp: tools/build.py writes `window.APP_BUILD = "<hash>"` at the top of .build/site/app.js and a check after
  the script tag in .build/site/index.html. On a mismatch the page re-fetches app.js/data.js/map-data.js once
  (cache: reload) and reloads; if that doesn't help it shows "This planner was updated — reload" instead of
  running old code silently. File names are unchanged, so the weekly publish steps stay the same.

## 2026-12-20 — print and PDF: whole pages, nothing cut
- One page-maker for print, the planner's PDF and saved offline copies (`pvPages`): every section and every day
  starts on a new A4 page; a page that nearly fits shrinks slightly, one that doesn't is split at 10 pt onto
  "(continued)" pages — only between whole table rows, list items or blocks, headings kept with what follows.
- "Download PDF" is now the print layout itself (one PDF page per printed page) instead of a sliced picture of the
  screen; the old screen-capture PDF code and its styles are gone. Offline copies' PDF no longer slices pages.
- Offline copies re-lay out their pages after edits (merge continued pages, rebuild, split again).
- Request confirmations ("Request: … See day 5") are left out of the printed trip notes — working notes, not advice.
- Print CSS keeps table rows, list items and paragraphs from breaking across sheets.

## 2026-12-19 — notes lines on printed pages
- Five ruled "✎ Notes" lines at the foot of: the at-a-glance overview and every day page (print, offline copies and
  their PDF), each day and the at-a-glance table in the planner's PDF, each one-page city summary, and under each
  day in the Excel itinerary (those rows are skipped when an edited Excel file is loaded back).
- The print overview is now one page: the trip notes & advice list moved to its own page.
- Day pages built from your own plan no longer print an empty "Details & directions" heading.
- Planner PDF: the at-a-glance heading, table and notes stay together (all of the glance box is placed; tighter table).
- Offline copies shrink an over-full print page to fit before printing / making the PDF, like the planner does.

## 2026-12-19 — offline copies can be printed, saved as PDF and edited by whoever receives them
- "Save offline copy" files now carry a toolbar and a small self-contained script (`offlineRuntime`, written into
  the file): 🖨 Print (the A4 print layout, works offline), 📄 Save as PDF (html2canvas + jsPDF from cdnjs; falls
  back to the print dialog's "Save as PDF" without internet), ✏️ Edit (all text editable, ✕ to remove a timeline
  line, "+ Add a line"; on Done lines sort by time, free-time gaps are recalculated, and day headings and timelines
  are copied into the print layout and overview), 💾 Save edited copy (a new HTML with the same buttons).
- Loading an edited copy into the planner restores the saved plan, then applies the day timelines edited in the
  file (`data-edited`). File names avoid "·", which made Chrome fall back to "download".

## 2026-12-18 — one-page city summaries (PDF)
- New download "🗺 One-page city summaries (PDF)" (left rail, and next to the other downloads under the plan):
  one A4 page per city visit — hotel (Chinese address for drivers, metro, GPS), getting in & out (train/flight
  times, airport ↔ hotel DiDi time and fare, station/airport names in Chinese), each day at a glance with weather,
  places on the plan with distance/how to get there/cost, nearest halal food and mosque, emergency numbers, ride
  app, exchange rate and the halal phrase. Type shrinks to fit one page. Works on claude.ai via downloads.

## 2026-12-17 — manual day edits recalculate travel, headings and maps
- Every item with a location now shows distance and travel time from the previous stop (sights included), and a
  "⚠ only N min to get here" badge when the gap is shorter than the trip (`dayHops`).
- "Fix overlaps & travel time" pushes items to start after the previous one *plus* the trip, keeping lengths.
- Items you type or rename are linked to a known sight or halal place in that city (coordinates, distance, pin).
- After an edit, the day heading, the Hotels-tab distance tables ("on your plan: day N") and the open map refresh
  at once. The day map now draws your actual timeline in order (hotel → stops → hotel), meals in green.
- Import layout: travel time before meals; a different halal place only if it's barely further; your own named
  meal place (unknown location) no longer borrows the halal suggestion's location.

## 2026-12-17 — load a plan from an HTML file
- "Load a plan" accepts .html/.htm files (and HTML pasted into the box):
  - an offline copy saved from the planner restores the whole plan exactly (route, hotels, flights, train times,
    edits, requests, lists) — offline copies now carry the plan as hidden JSON (`#planner-state`), with Undo;
  - an older offline copy or a planner page saved with "Save page as" is read from its day cards (city + each
    timed item) and set as exact days;
  - any other page (blog, email) is turned into text (one line per block, blank line before headings) and read
    like a pasted plan.
- "Save offline copy" now works on the claude.ai page too (through the downloads permission, like PDF/Excel).

## 2026-12-17 — the itinerary is built around a pasted plan; headings match the day
- Day headings now come from the day's actual timeline (your own items, edits and imports), not from the
  planner's original picks — on screen, print/PDF, Excel and the text summary.
- Pasting a day-by-day plan now makes those days *yours*: the planner picks no extra sights or fillers there
  (`state.ownDays`), keeps only breakfast, check-out, train/flight, check-in, and adds a halal lunch/dinner
  (nearest to where you are, a different one each meal) only where you didn't name one.
- Your items are laid out in your order (morning → afternoon → evening) with real visit lengths and travel time
  between them; far sights get travel there and back; a town like Furong becomes one outing (last train checked).
  Over-full days are shortened (evening first) and, if still too full, the last daytime items are left out and
  named in the report.
- Travel days with plans: an early estimated train/flight (leave the hotel ~07:00), or one timed to the check-in you
  wrote ("Checkin at hotel 12:30"); marked as estimated on the city card. Booked times you entered always win.
- Parser fixes: "06:15" is the morning; "7-Eleven" isn't read as a time; "Dinner at <halal place> … Wangfujing"
  stays a meal; your own meal wording ("Food street near Tianfu…") is kept as the title.

## 2026-12-17 — airport ↔ hotel distance and DiDi time
- data.js: `AIRPORT_INFO` / `CITY_AIRPORTS` — every airport the cities use, with OpenStreetMap coordinates (main
  airport first; Daxing, Hongqiao and Shuangliu as alternatives).
- Itinerary: the arrival card, the "To the hotel" step, the departure card/"leave for the airport" step and internal
  flight days now show road distance, DiDi (or HK/Macau taxi) time without traffic → rush hour, and the fare range,
  plus where to find the ride-hailing pick-up. Hotels tab "Arriving" lists every airport for the city.
- Planning now uses that ride time from your own hotel instead of a fixed per-city guess (e.g. Tianfu ~90 min,
  Beijing Capital ~45 min), for landing → hotel, leave-by times and internal-flight lead times.
- Model: road ≈ 1.35 × straight line, ~65 km/h on expressways (45 km/h under 30 km), city taxi tariff with the
  mainland's +50%/km over 15 km; ±15–30% range. Estimates, not quotes.

## 2026-12-17 — the owner's own places located
- Geocoded with OpenStreetMap (Nominatim) and checked against travel sources; appended to each city's places
  (ids unchanged): Beijing Fangzhuanchang No. 69 (marked NOT halal – pork sauce); Shanghai Pain Chaud (256 Jianguo
  Rd W), 1000 Trees (600 Moganshan Rd), Haichang Ocean Park (Lingang), The Louis LV ship (HKRI Taikoo Hui), North Bund
  riverside, Manner Coffee riverside (国客滨江店), Warehouse No. 3 restaurant (新世界城店); Zhangjiajie 72 Qilou;
  Chengdu IFS panda, Jinjiang river cruise (Dongmen Wharf), Jiaozi twin towers, SKP bamboo towers, SHUYANFU
  (approximate, Dongjiao Memory); Shenzhen DJI Sky City, Talent Park drone delivery, Shuiwei night market.
- Chengdu halal: The Sultan (Taikoo Li), Tianfanglou by Huangcheng Mosque, Qudamah (no location yet). Huangcheng
  Mosque now has coordinates.
- Plan import: nicknames for the owner's spellings (72 wonders, Highchung ocean park, LV giant wheel, The Manor,
  Warehouse no 3, Shuyfu, Vitility bamboo towers, Tianfu twin towers, IFS, DJI HQ, drone food delivery, Futian
  night market, Yuyu garden).
- Not found: Taihu Town (Beijing), Cooscoos and 559 Coffee (Chengdu), "Fat old man" halal street.

## 2026-12-17 — distances from the hotel and city maps
- Hotels & halal food tab: per city, "How far is everything from <hotel>?" — every sight, halal restaurant and mosque
  with coordinates, nearest first: straight-line distance, a band (walk / close / metro or taxi / far), the usual way
  there with time and fare (same estimate as the itinerary), the day it's on the plan, and the 2 nearest other sights;
  plus a table of distances between the planned places in that city (green under 2 km).
- Map tab: "Everything near your hotel" buttons per city — hotel pin, 1/3/5/10 km rings, every place numbered as in
  the table (red on the plan, grey other sights, green halal, teal mosques). Far day trips (>12 km) are off-screen.
- Excel Key info lists the same distances. Places you added yourself have no coordinates, so they aren't measured.

## 2026-12-16 (evening) — Excel redesign and round trip; PDF on the claude.ai page
- Excel download redesigned to match the page: Overview with summary cards, route line, "At a glance" table and
  coloured notes; a new editable Route sheet (start date, City drop-down, Nights); Itinerary days styled like the day
  cards (red "Day n" stamp, title band, stay/weather/halal line, type icons and colours, Type drop-down, time checks).
- Hidden "_planner" sheet records the plan as exported; loading the file back applies only the days that changed
  (plus earlier edits), the Route sheet sets cities/nights/start date, and edits follow the same day of the same city
  stay when nights change.
- Download PDF now works on the claude.ai page (downloads capability) instead of showing "blocked".

## 2026-12-16 (later) — plan import understands free-form lists
- Paste box in "Load a proposed plan" (no file needed).
- Text reader: city headings with their own Day 1, Day 2… (each city's Day 1 = arrival day; nights = days listed);
  a block before any city heading takes the city most of its places belong to; Morning / Afternoon / Evening /
  Night / Dinner / Lunch headings; items sharing a heading share its time in order (evening starts after a requested
  dinner); "Train X to Y 08:00–11:58" sets that leg; list headings ("Cafe list:", "Cafes:", "Shopping :", "Perfumes")
  save that city's lists, shown under "Your lists" in Hotels & halal food; check-in / arrival / departure lines skipped.
- Spelling fixes for near-miss place names (kept only when they produce a known place); nicknames "Avatar mountains"
  (National Forest Park), "72 wonders towers" (Qilou), "Bund".
- Name matcher: city names and everyday words (cruise, French, bakery, mall, coffee…) no longer match a place alone.
- Meals at a place the planner doesn't know keep its name ("Lunch — Sultan Lebanese").

## 2026-12-16 — load a proposed plan from a file
- New "📂 Load a proposed plan (Excel or text file)" button (form and itinerary summary). Reads .xlsx (ExcelJS),
  .csv/.tsv, .txt and .md:
  - Excel export or any table with a Day column: cities per day set the route and nights; a date sets the start;
    days with a full schedule (4+ timed rows) are set exactly as edits; other rows become requests with their times.
    Days written for a different city than the new route are re-planned instead.
  - Text: "Beijing 3 nights", "Start 20 Dec 2026", "Day 2: 9am Forbidden City; Jingshan Park" → route, date, requests.
  - Arrival/departure lines and lines with no day are listed as "not used". A summary shows each request's outcome;
    Undo restores the previous plan.
- Name matcher: a place now also matches on the first two words of its name ("Yu Garden", "West Lake").
- Pop-up dialogs scroll on small screens.

## 2026-12-14 — weekly refresh, no data changes
- Rates unchanged: RBA 10 Dec A$1 = ¥4.3971 → CNY A$0.227 (XE 11 Dec 4.3619 would give 0.229 — one-day move, not
  applied). No official RBA HKD figure found this week (other sources 5.09–5.15, timestamps unreliable): HK$ 0.193 and
  MOP 0.187 kept.
- Entry rules: visa-free to 31 Dec 2028 still current (SettleAU checked 12 Dec, Time Out); no further change.
- Shenzhen Airlines SYD–SZX due to start 14 Dec, no delay reported (checked 7 Dec).
- Not re-checked: climate, hotels, halal lists, routes. Next run should start with hotels and halal lists.

## 2026-12-07 — weekly refresh: visa-free extended to 2028
- **Entry rules — changed:** China extended the 30-day unilateral visa-free policy for 49 countries, Australia included,
  to 24:00 on 31 Dec 2028 (MFA announcement 1 Dec 2026; Chinese Embassy in Australia notice 2 Dec). Sources: SBS
  Chinese, Travel Weekly, Time Out, news24/news.com.au (citing Smartraveller), newpoint.com.au. MFA/embassy pages not
  opened directly (fetching is blocked here); reports are consistent. Updated app.js: Before-you-go text, the trip
  warning (now only for trips ending after 31 Dec 2028), and the printed key-info line; REFRESH.md search terms.
- **Exchange rates:** RBA 3 Dec: A$1 = ¥4.4099, HK$5.1864 → 1 CNY ≈ A$0.227 (was 0.225), HK$1 ≈ A$0.193 (was 0.192),
  MOP 1 ≈ A$0.187 (peg). Sources: rba.gov.au exchange-rate RSS, exchangerate.dev (RBA table).
- Not re-checked this run: climate, hotels, halal lists, routes (checked 23–30 Nov), Furong last trains (unconfirmed).

## 2026-12-06 — Chinese cards to show drivers & staff
- New "🀄 Chinese cards (PDF)" button (form and itinerary summary): half-A4 cards, two per page with a cut line —
  halal card, greetings, halal & help questions, then per city: hotel (with the Chinese address the traveller pastes
  into the new field under "Your hotel"), places on the plan (`zh` names), stations & airports, halal food & mosques,
  and an emergency card. Uses only Chinese already in the data or the phrase list — nothing machine-translated.
- Added `CN_STOPS` in data.js: official Chinese names of each city's main stations and airports (HK/Macau in
  traditional characters). Check these if stations change (e.g. a new main station).
- On claude.ai the PDF is saved through the `downloads` capability; Excel and cards share one save helper.

## 2026-12-05 — Download Excel
- New "📊 Download Excel" button next to Download PDF: an .xlsx built in the browser with ExcelJS 4.4.0 (cdnjs), same
  content and colours as the print layout — Overview, Itinerary (one printed page per day, real dates/times, map
  links, A$ prices), Key info (with border-form links), Checklist, Phrases. A4, fit to width, repeating header row.
- On the claude.ai page it saves through the page's `downloads` capability (declared with `sample`); elsewhere it uses
  the existing download box. No data changes.
- Follow-up: the button was only in the itinerary summary; added "📊 Download itinerary as Excel" under "Build my
  itinerary" next to the PDF button too, and a message if pressed before an itinerary exists.

## 2026-11-30 — weekly refresh
- **Exchange rates:** RBA 27 Nov: A$1 = ¥4.4380 (rba.gov.au), HK$5.2185 (ozfinancehub, RBA-sourced) → CNY unchanged at
  A$0.225; HK$1 ≈ A$0.192 (was 0.191); MOP 1 ≈ A$0.186 (peg).
- **Entry rules:** no 2027 extension yet. At the 17 Nov MFA briefing spokesperson Guo Jiakun said China "is assessing
  relevant policies" (referchina, deeparrival, chopmarkchina). Wording unchanged; still ends 31 Dec 2026.
- **Flights:** Shenzhen Airlines SYD–SZX still due 14 Dec, 4/week; ZH816 dep SYD 22:30 arr SZX 05:25, ZH815 dep SZX
  00:20 arr SYD 13:40 (Aerotime, Traveltalk — Sept announcements, no later change found). Times added to the note.
- **Hotels:** Sofitel Xi'an on Renmin Square confirmed (Accor, Michelin 2025); Wynn Palace operating (World's 50 Best
  extended list 2026, extension approved July 2026). No closure news found for the other suggested hotels; not each
  individually confirmed.
- **Day trips:** Furongzhen → Zhangjiajie West last train not confirmed (Jishou departures run to 22:14 per
  travelchinaguide, Apr 2026); "around 21:30–21:50 — check 12306" left as the safe wording.
- Climate: not re-checked (rarely changes).

## 2026-11-23 — weekly refresh
- **Exchange rates (A$ weaker):** RBA 19 Nov: A$1 = ¥4.4512, HK$5.2382 (18 Nov: ¥4.4798, HK$5.2722) → 1 CNY ≈ A$0.225
  (was 0.218), HK$1 ≈ A$0.191 (was 0.187), MOP 1 ≈ A$0.185 (peg). Source: rba.gov.au exchange-rate RSS, ozfinancehub.
- **Entry rules:** still no official 2027 extension of the 30-day visa-free arrangement (trackers checked 16–20 Nov:
  babagoeschina, chopmarkchina, viatsy). Slovakia's foreign minister said on 10 Nov that China is ready to extend for
  Slovaks — no Chinese notice for Australia or others. Wording unchanged.
- **Intercity:** Guangzhou South–HK West Kowloon updated to ~45 min–1 h, ¥185–215 2nd class, ~24 trains/day each way
  (was ~50 min–1 h, ¥200–250) — sz.gov.cn (24 pairs from late Sept 2026), trip.com, travelchinaguide, chinahighlights.
  HK–Macau ferry updated to HK$192–212 economy, HK$242 night (was HK$175–200): fares rose 25 Apr 2026 — Macau Daily
  Times, GGRAsia, Macau Post Daily (TurboJET HK$194/212/242; Cotai Class HK$192/209/242). Changed in data.js and BOATS.
  Bridge bus HK$65–70 not re-checked.
- **Places/transport checked, unchanged:** HK Airport Express to Kowloon HK$105 Octopus (mtr.com.hk).
- **Halal/mosques:** Hongchangxing (1 South Yunnan Rd, Shanghai), Jia San Guantang Baozi (Beiyuanmen, Xi'an), Islamic
  Centre Canteen (Oi Kwan Rd, Wan Chai) all still listed (zabihah, smartshanghai, openrice, discoverhongkong) — no 2026
  closure found, but no 2026 confirmation of opening either. Huaisheng Mosque, Guangzhou: one guide says it "now opens
  only to Muslims"; not confirmed by gz.gov.cn, so not changed — worth checking before a non-Muslim visit.
- Not covered this run: hotels other than booked ones, Furong/Zhangjiajie last trains (set 6 Nov), climate (rarely
  changes). Sydney flights: Shenzhen Airlines SZX–SYD still due 14 Dec.

## 2026-11-16 — weekly refresh (first weekly run)
- Exchange rates unchanged (¥ 0.218, HK$ 0.187, MOP 0.182): OFX HK$5.338 per A$1 (13 Nov), Wise 5.314, XE 5.315; no
  dated AUD/CNY quote this week beyond Pluang 0.21793 (11 Nov).
- Entry rules: still no official 2027 extension of the 30-day visa-free arrangement. A German visa site
  (buch-dein-visum.de, ~12 Nov) reports China has signalled willingness to extend to end of 2027 — not confirmed by MFA
  or NIA; wording unchanged. Border forms re-checked 13 Nov (see that entry).
- Covered earlier this week and not repeated: Sydney flights (9 Nov), payments (10 Nov), 240-hour transit (12 Nov),
  Forbidden City (13 Nov), Beijing halal (14 Nov).
- **Places:** Peak Tram fare updated from ~HK$88 return to HK$116 return / HK$82 single, same price every day, HK$182
  with Sky Terrace 428 (Peak Tramways press release, effective 29 Dec 2025, thepeak.com.hk; SCMP on single pricing).
  Checked and unchanged: Terracotta Army ¥120 (one site claims ¥100 Dec–Feb, unconfirmed), Panda Base ¥55 (online
  booking only), Shanghai Tower ~¥180, Great Mosque of Xi'an free for Muslims / ~¥25 others (¥15 off-season per some
  sources; closed to visitors before 13:00 Fridays).
- **Intercity:** Beijing South–Shanghai Hongqiao 2nd class quoted ¥553–695 across sources (seat61, chinavigators,
  chinafortravelers citing 12306); current text "¥550–670" left as is.
- **Mosques:** Kowloon Mosque — no 2026 visitor info found; unchanged.
- Not checked this run: hotels other than booked ones, halal lists outside Beijing, ROUTES/BOATS beyond Beijing–Shanghai,
  OUTINGS train times, climate. Start next run with these.

## 2026-11-15 — refresh schedule changed to weekly
- At the owner's request the scheduled refresh now runs weekly (Mondays 08:59 Sydney) instead of daily, covering the
  whole checklist each run. REFRESH.md and the page footer ("Checked weekly.") updated. No data changes.
- Merged an edit made on the live page (version 1794708049-f3f1): booked Chengdu hotel is now Holiday Inn Express
  Chengdu Tianfu Square (52 Jindun Rd), and the guide box shows the nearest bullet-train station.

## 2026-11-14 — no data changes
- Rates unchanged (¥ 0.218, HK$ 0.187, MOP 0.182): Wise/XE ~HK$5.31–5.32, ~¥4.52–4.58 per A$1, none dated today.
  Visa-free: still no 2027 extension (only Russia, announced 20 May 2026 — english.www.gov.cn, CGTN). Rotation: Beijing
  halal — Donglaishun Wangfujing flagship still listed (Beijing APM, 138 Wangfujing, 5F — beijing.gov.cn, zabihah);
  Jubaoyuan not re-confirmed (no 2026 source found either way), left as is.

## 2026-11-13 (daily) — no data changes
- Rates unchanged (¥ 0.218, HK$ 0.187, MOP 0.182): Wise HK$5.342 / XE 5.318 per A$1 match; no AUD/CNY quote dated today
  found. Visa-free: still no 2027 extension announced (chinaeasymode, chinavisacheck, blisstravel; AirAsia blog's
  "2027 pilot" claim contradicts all others and is ignored). Rotation: Forbidden City ¥60 Apr–Oct / ¥40 Nov–Mar,
  booking 7 days ahead from 20:00 — matches current text (trip.com, realchinatrip; Palace Museum site not checked).

## 2026-11-13 — border forms with links; live page merged back
- New "Forms at each border — step by step" panel in Before you go, plus 📝 lines on the arrival, border-crossing and
  departure days, with official links (`BORDER_LINKS` in data.js):
  - China: online arrival card at s.nia.gov.cn/ArrivalCardFillingPC (live since 20 Nov 2025, free; paper/QR fallback —
    Israeli embassy Beijing notice, entrycardguide, chinasimply). Filing window given as 24 h or 72 h by different
    sources, so the app just says "up to a few days before". Health declaration abolished 1 Nov 2023 (symptoms only).
    Customs: declare over ¥20,000 yuan cash / US$5,000 foreign cash. Paper departure cards: unclear, so "staff will tell you".
  - Hong Kong: arrival/departure cards abolished 16 Oct 2024 (ImmD annual report 2024, press release 27 Jan 2025).
  - Australia: paper Incoming Passenger Card still the default; digital Australia Travel Declaration on some Qantas
    flights (Qantas app, up to 72 h before), nationwide by end 2027 (abf.gov.au newsroom, ABF IPC FAQ). Cash A$10,000+
    must be declared (AUSTRAC). No outgoing passenger card.
  - Link pages were taken from search results; direct fetching is blocked in this environment, so home pages are used
    where a deep link couldn't be confirmed (english.customs.gov.cn, customs.gov.hk, fsm.gov.mo, immd.gov.hk).
- Merged the live claude.ai page (version 1794182812-6735) back into this branch with a three-way merge against 4edd3d1:
  booked hotels in data.js and the "✅ Booked" hotel feature in app.js are now in the repo; newer date/rates kept.

## 2026-11-12 — daily refresh
- Exchange rates: 1 AUD ≈ HK$5.34 (Wise 5.342, TradingView 5.347, Yahoo 5.338) → HK$1 ≈ A$0.187 (was 0.185);
  MOP 1 ≈ A$0.182 from the peg. CNY unchanged at A$0.218 (Pluang 0.21793, 11 Nov).
- Entry rules: still no 2027 extension of the 30-day visa-free arrangement (CGTN, visapreflight, blisstravel; only Russia
  extended to 2027). Rotation: 240-hour transit now covers 57 countries (Kyrgyzstan and Vietnam added 20 Aug 2026 —
  english.www.gov.cn, en.hainan.gov.cn, en.shaanxi.gov.cn); app.js wording updated from 55 and now names Australia.
  Hong Kong 90 days for Australians not re-checked today.
- Not published to the claude.ai page — the live page (version 1794182812-6735) still has booked hotels / app.js changes
  not in this repo.

## 2026-11-11 — daily refresh, no data changes
- Rates unchanged (¥ 0.218, HK$ 0.185, MOP 0.180): Wise/XE ~HK$5.375–5.39 per A$1 and ~¥4.58, but no quote dated 11 Nov found.
  Visa-free: still no 2027 extension announced (chinaeasymode, visapreflight, chinavisacheck; third-party sites). Not
  published to the claude.ai page — the live page (version 1794182812-6735) still has booked hotels / app.js changes not in this repo.

## 2026-11-10 — daily refresh
- Exchange rates: 1 AUD ≈ ¥4.58 (OFX, 10 Nov) / CNY 1 ≈ A$0.2169 (Pluang, 10 Nov) → 1 CNY ≈ A$0.218 (was 0.217);
  1 AUD ≈ HK$5.37–5.43 (XE 9 Nov 5.374, Coinbase 10 Nov 5.37–5.43, OFX 5.43) → HK$1 ≈ A$0.185 (was 0.182 — yesterday's
  5 Nov quote was stale); MOP 1 ≈ A$0.180 from the MOP 1.03 = HK$1 peg.
- Entry rules: still no announcement extending the 30-day visa-free arrangement past 31 Dec 2026 (chinaeasymode as of
  4 Nov, trip.com, chinavisacheck). Third-party sites only; nothing official checked. Wording unchanged.
- Payments (rotation): ¥200 fee-free / 3% above still the consensus (chinavigators, travelofchina, chinatravelsorted);
  no official Alipay/WeChat page checked. Wording unchanged.
- **Not published to the claude.ai page** — same reason as 9 Nov: the live page (version 1794182812-6735, unchanged
  since) still has booked hotels and app.js changes that are not in this repo.

## 2026-11-09 — daily refresh
- Exchange rates: 1 AUD ≈ ¥4.58–4.61 (Xe 8 Nov, Forbes Advisor 9 Nov; RBA 4.60 on 6 Nov) → 1 CNY ≈ A$0.217 (was 0.214);
  1 AUD ≈ HK$5.49 (moneyexchangerate.org, 5 Nov) → HK$1 ≈ A$0.182; MOP 1 ≈ A$0.177 from the MOP 1.03 = HK$1 peg.
- Entry rules: no extension of the 30-day visa-free arrangement beyond 31 Dec 2026 announced yet (chinaeasymode, tripprof,
  chinavisacheck, as of early Nov 2026). Wording unchanged.
- Flights (rotation): Shenzhen Airlines starts Shenzhen–Sydney nonstop 14 Dec 2026, 4/week, A330-300 (Destination NSW,
  Executive Traveller, AeroRoutes) — added to the Shenzhen flight note; `direct` left false until it is operating.
  A single source says China Southern also flies SZX–SYD 3–4/week — not confirmed, not added. Other Sydney nonstops
  (Air China PEK, Sichuan TFU, Juneyao PVG) still listed by aggregators; no 2026 timetables checked.
- **Not published to the claude.ai page.** The live page (version 1794182812-6735) has changes that are not in this repo:
  booked hotels (Beijing: Guo Ji Yi Yuan Hotel; Shanghai: Hanting Waitan Jiujiang Road; others), a "✅ Booked" hotel
  feature in app.js, and an 8 Nov refresh (rates ¥ 0.218, HK$ 0.186, MOP 0.180). Publishing this build would have wiped
  them, so the page was left as is. The live files need to be merged into this branch before the next publish.

## 2026-11-06 — added Furong Town (芙蓉镇)
- New city "Furong Town" (Yongshun County, western Hunan): coordinates 28.7431, 109.9462 (Wikipedia).
- Access: high-speed train Zhangjiajie West → Furongzhen, 20–30 min, ~¥40, roughly 07:30–21:40 (Trip.com, China Discovery,
  chinalocalhelp); taxi/minibus ~10 min (~¥15) to the old town; DiDi may not operate.
- Ticket ~¥108 (3 days, often ¥60–90 online) from one guide — not confirmed for 2026, marked "check".
- Night lights start 18:30–19:30 depending on source/season, until ~22:30; waterfall low in Dec–Feb.
- Hotels from Trip.com listings (Tianquan Inn, Furong Town Waterfall View Inn, Tusi Xuanfu); coordinates approximate.
- No halal restaurants found; noted plainly.

## 2026-11-05 — baseline
- Exchange rates: 1 CNY ≈ A$0.214 (XE, Wise, Ria, 1 Nov 2026); HK$1 ≈ A$0.179 and MOP 1 ≈ A$0.174 from the
  most recent quotes found (HK$ dated late Aug–Oct 2026; MOP derived from the HK$ peg).
- Entry rules for Australians: 30 days visa-free per mainland entry, to 31 Dec 2026 (Smartraveller); Hong Kong 90 days.
- Sydney nonstops: Beijing (Air China), Shanghai (China Eastern/Qantas codeshare, Juneyao), Guangzhou (China Southern),
  Chengdu (Sichuan Airlines), Hong Kong (Cathay Pacific, Qantas).
- Hotel coordinates are approximate (to a few hundred metres).
