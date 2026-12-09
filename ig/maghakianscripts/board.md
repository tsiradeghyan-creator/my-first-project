# @maghakianscripts — board

Statuses: Նոր գաղափար → Հաստատված → Սցենարը պատրաստ → Դիզայնը պատրաստ → Հրապարակված.
Ids: M-MMDD-N. Newest on top inside each section.

## Նոր գաղափարներ

### 2026-12-09 (agent 1, scheduled; Apify-ն սպառված էր, հետազոտությունը՝ web-ով)
Աղբյուրներ. Newengen «Instagram Trends: December 2026» (updated 2026-12-04), Later «Instagram Reels Trends» (2026-12-04),
Fastlane «Reels algorithm 2026» (vendor blog, 2026-07-27), portfolio.md (maghakianscripts.com/projects, 2026-11-26)։
Peer-երի outlier-ներ այս անգամ չկան. Apify-ն $5.01/$5 է (ցիկլը նորանում է 2026-12-30), Firecrawl-ի օրական լիմիտն էլ էր սպառված։

- **M-1209-1 · carousel «Maghakian Scripts 2026 Wrapped»** (safe)
  - Hook 1: «Մեր 2026-ը թվերով» · Hook 2: «7 նախագիծ, 3300+ էջ, 1 տարի»
  - Format: carousel 8 slide 1080×1350, Spotify Wrapped ոճ սև/գրաֆիտ + #D90429; նոր թվային template (`reels/engines/carousel-shatter`-ի տառատեսակներով ու glyph check-ով, առանց shatter-ի)
  - Why now: «2026 Wrapped» carousel-ը Newengen-ի դեկտեմբերի ցուցակում առաջինն է (2026-12-04)։ Տարվա վերջը. save-երի ամենաուժեղ պատուհանը։
  - Material: portfolio.md-ի 2026 տողերը. «Պատերազմից հետո կյանք կա» (ներկ.), «Ճերմակ շապիկ» (ֆիլմ), «Բլոկադա» (ներկ.), «Օպերացիա Սոս» 16, «Se.La.Vi» 10 մաս, «Մի գեղեցիկ օր» 50+ (ընթացքում), «Սոս 911» 16 = 7 վերնագիր, 92+ սերիա/մաս, ≈3,300+ էջ (հաշվարկ՝ 35 էջ/սերիա, «մոտ»)։ Պոստերներ՝ Տիգրանից (ոչ գործակալության էջից)։
  - CTA: «Պահիր» + «Գրիր՝ որը՞ դիտեցիր» comment-ում
  - Risk: Տիգրանը հաստատում է, որ 7-ն էլ 2026-ին են եթեր/բեմ հասել, ու ալիքների անունները։ Թվերը՝ «մոտ»։

- **M-1209-2 · reel «80 000 էջ»** (how it's made + proof)
  - Hook 1: «Մեկ սերիա = 35 էջ։ Մենք գրել ենք 2300-ից ավելի» · Hook 2: «Սա մեր 10 տարին է թղթի վրա»
  - Format: reel 30–35 վ, beat-locked `reels/engines/reel`. Թղթի դարսը աճում է հաշվիչով (1 սերիա → 1 սերիալ → 48 նախագիծ → 80 000+ էջ), վերջում՝ գրամեքենա ու լոգո։ Ձայն՝ trailer hits, ոչ մի ծնգլ-ծնգլ։
  - Why now: 2016 → 2026 = 10 տարի սցենար գրելու մեջ (portfolio.md)։ Ալգորիթմ՝ DM-ով ուղարկելը ամենաուժեղ ազդանշանն է (Fastlane), թվով reel-երը ուղարկում են։
  - Material: portfolio.md-ի թվեր (48 · 2,300+ · 80,000+ էջ · 2016-ից)։ Կադրեր՝ թղթի դարսի իրական նկարահանում (Տիգրանը կամ սեղանին թղթեր) կամ կոդով անիմացիա։ Նախկին reel-երի footage-ը չի կրկնվում։
  - CTA: keyword «ՍՑԵՆԱՐ» (DM տեքստը դեռ սպասում է հաստատման՝ ig/comments/ՍՑԵՆԱՐ.md)
  - Risk: «10 տարի»-ն հաշվում ենք 2016-ից. հաստատիր։ Էջերը հաշվարկ են. գրել «ավելի քան»։

- **M-1209-3 · reel «Այն ժամանակ / Հիմա»** (trend)
  - Hook 1: «2017. առաջին սերիալը։ 2026. մեծ էկրան» · Hook 2: «Արևը նույնն է։ Մենք՝ ոչ»
  - Format: reel 20–25 վ, զույգ կադրեր before/after `reels/engines/reel`-ով (transition «paper»)։ Ձայն՝ մեր CC/trailer track (երգը չենք դնում, տես risk)։
  - Why now: Later-ի 2026-12-04 trend «The sun is the same»՝ հին ու նոր լուսանկարներ զույգով, աճը ցույց տալու համար։
  - Material: «Օտարը» (2017, 99 սերիա) → «Ճերմակ շապիկ» (2026, ֆիլմ)։ Անիի/Տիգրանի արխիվային նկարներ 2016–2017-ից (առաջին էջ, առաջին նկարահանում) + 2026 պրեմիերայի նկարներ։ Տիգրանը տրամադրում է 4–6 զույգ։
  - CTA: «Ուղարկիր նրան, ով նոր է սկսում»
  - Risk: բիզնես հաշիվը չի կարող Pink Floyd-ը դնել (licensed audio՝ միայն creator հաշիվներին, Newengen)։ Արխիվային նկարների հեղինակային իրավունք։

- **M-1209-4 · carousel «Ամանորյա սերիա. 7 կանոն»** (writer's room, bold)
  - Hook 1: «Ամանորյա սերիան ամենադժվարն է. ահա թե ինչու» · Hook 2: «Ամանորյա սերիա գրելու 7 կանոն»
  - Format: carousel 9 slide (հարց → 7 կանոն → CTA), brand ոճ, Montserrat/Bebas Armenian
  - Why now: դեկտեմբերը ալիքների ամանորյա թողարկումների ամիսն է. մերոնք էլ ունեն «Oké» ամանորյա գաղտնիք (2024, ֆիլմ, portfolio.md)։ Educational carousel = save-եր։
  - Material: կանոնները գրում է Անին կամ հաստատում (ոչ մի մեջբերում իր անունից առանց իր տեքստի)։ «Oké»-ի մասին միայն վերնագիր/տարի, սյուժեն՝ եթե Անին տա։
  - CTA: նոր keyword «ԱՄԱՆՈՐ» → DM-ով checklist «ամանորյա սերիա»։ Agent 2-ը կգրի DM տեքստը ig/comments/ԱՄԱՆՈՐ.md։
  - Risk: «Oké»-ի կադրեր՝ ալիքի թույլտվությամբ կամ ընդհանրապես առանց։ Կանոնները՝ Անիի փորձից, ոչ գեներացված։

- **M-1209-5 · reel «Պրոդյուսերի նամակը Ձմեռ պապին»** (bold, Տիգրանը կադրում)
  - Hook 1: «Սիրելի Ձմեռ պապ, ես պրոդյուսեր եմ…» · Hook 2: «Ինչ է ուզում պրոդյուսերը Նոր տարվան»
  - Format: reel 25–35 վ, Տիգրանը կարդում է ցուցակը կադրում (կամ ձեռքով գրված թուղթ), կտրուկ cut-եր, մեկ տող = մեկ կադր։ Original audio (իր ձայնը)։
  - Why now: «Dear Santa» trend (Later, 2026-11-20) ու «Christmas list» (Later, 2026-12-04)։ @uralmoviepark-ի ոճը՝ արտադրությունը պրոդյուսերի աչքով։
  - Material: Տիգրանի իրական ցուցակը (եղանակ, դերասանը ժամանակին, առանց reshoot-ի, լոկացիան չչեղարկվի…)՝ իր բառերով։ Agent 2-ը կգրի 2–3 տարբերակ, նա կընտրի։
  - CTA: «Ուղարկիր քո պրոդյուսերին» (sends)
  - Risk: հումորը չպետք է ծաղրի կոնկրետ ալիք/դերասան։ Կադրում հանդես գալու Տիգրանի համաձայնությունը։

## Առաջարկվող peer-եր (Tigran approves)
### 2026-12-09 — handle-ները ՉԵՆ ստուգված (Apify/Firecrawl սպառված). հաջորդ run-ին կստուգեմ
- No Film School (`@nofilmschool`?) — կինոարտադրության կրթական պոստեր, մեր «How it's made»-ի մոդել։
- StudioBinder (`@studiobinder`?) — breakdown, shot list, call sheet carousel-ներ. line producer-ի թեմա։
- The Black List (`@theblcklst`?) — սցենարների շուկա, buyer-ների լսարան։
- ScreenCraft (`@screencraft`?) — մրցույթներ, սցենարական խորհուրդներ։
- Հայկական. Kinodaran, ARMFLIX, SHANT-ի էջերը՝ որպես լսարանի ու թողարկումների աղբյուր (մեր գործընկերներն են, ոչ մրցակից)։

## Հաստատված

## Սցենարը պատրաստ

## Դիզայնը պատրաստ
- **M-1207-1 · carousel «Բեկորներ»՝ ապրիլից մինչև եթեր** (10 slides + slide-1 video, shattered-glass panorama, engine `reels/engines/carousel-shatter`). **Blocked:** slide 3 logline and slide 4 flashback line came from the site and Tigran says the logline is wrong (2026-12-07); waiting for the correct logline. Slide 7 "≈2.5 months" and slide 9 "2022" need his confirmation. Keyword: ՍՑԵՆԱՐ.
- **M-1206-2 · reel «Գաղափարից մինչև եթեր» v2** (48.7 s, Epic Symphonic Dubstep — SoundFlakes, CC BY 4.0, credit in caption). Footage: Blokada trailer, Bekorner teaser, Mi gexecik or anons (YouTube), Ani's typewriter photos. Keyword: ՍՑԵՆԱՐ.
- **M-1206-1 · reel «Ով ով է կինոյի հրապարակում» v2** (48.9 s). Poster wall of the best projects.
- **M-1205-1 · carousel «Սերիալի բայբլ»** (7 slides).

## Հրապարակված
_(date · link · footage used · numbers after 7 days)_
