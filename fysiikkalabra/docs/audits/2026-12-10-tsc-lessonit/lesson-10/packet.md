# Review packet: Lesson 10 · Apollo 13: Failure, Innovation and Problem-Solving (71.10j)

You review the whole page `transatlantic-lesson-10.html` (source `jaksot/transatlantic/lessons/lesson-10.json`). Course: ENA/FY Transatlantic Space Camp, students 16-19, English only (non-native speakers), 75-minute lesson: input 25 / work 35 / wrap-up 15 min (blueprint section 3 row 10: energy budget allocation as a calculation table (no simulation), mechanical adapter model capped at 20 min of work and modelling only, Book Club III, Mission Failure Analysis in a fixed 5-question frame). House rules: no promises, no names of people, no logos, no student-data collection, safety first (the adapter is NOT a breathing or life-support device: stated on the page), values with units in LaTeX, decimal point, a model solution for every exercise, MAFY values first (g = 9.81 m/s^2).

Sources: three NASA pages were opened and read (their text was read in this session): Apollo 13 Mission Details, Apollo 13 The Successful Failure, The Hard-won Triumph of the Apollo 13 Mission 45 Years Later. Every Apollo 13 fact on the page (dates 11, 13, 17 April 1970; about 200 000 miles; two of three fuel cells lost; 15 min of power left in the command module; lunar module built for 45 h, stretched to about 90 h; use of energy cut to one fifth and 20 % of lunar module power left at release; lunar module designed for two people for two days, carrying three for about four days; square canisters against round openings, joined with plastic bags, cardboard and tape; heater voltage raised from 28 V to 65 V in 1965 with the thermostatic switches not changed; other warning signs unheeded; canisters of lithium hydroxide remove carbon dioxide; the words 'Houston, we've had a problem here') is from those pages. Everything else numerical (the example spacecraft's powers, battery 36 kWh, trip 60 h, the rover, the logger, the example heater of Exercises 4-5, the adapter sizes) is made-up example data, labelled so. Miles to km uses 1 mile = 1.609 km. Figures (drawn for this course): `kuvat/l10-failure-chain.svg`, `l10-energy-budget.svg`, `l10-adapter.svg`.

Screenshots: `after-390-NN.png`, `after-1280-NN.png` in this folder (tiles of the whole page, every box open). Please open ALL of them, not a sample, and say how many you opened.

Report format: VERDICT PASS or FAIL, then Major / Minor findings with block id and one line of evidence.

---

## [teksti] question: Essential question
What happens when technology fails?


## [kuva] fig-chain: 
ALT: A chain of five boxes joined by arrows, three on the top row and two below, read left to right. 1: heater switches not updated for 65 volts. 2: oxygen tank damaged by overheating. 3: 13 April 1970, tank explodes, electricity and oxygen are lost. 4: crew moves to the lunar module, built for two people for two days. 5: carbon dioxide rises, adapter of bags, cardboard and tape.
CAPTION: Figure 1. The chain of events of Apollo 13 in five steps, from NASA's account (see Sources). The accident did not have one cause. Drawn for this course.

## [lista] objectives: Learning objectives
_By the end of this lesson you can:_
- tell the facts of the Apollo 13 mission from the details that stories change, using NASA as the source;
- share a limited electrical energy between systems with $E=Pt$, keep a reserve and say which systems cannot be switched off;
- build a simple mechanical model of an adapter from a few materials and test it against criteria set before you build;
- write a Mission Failure Analysis in five questions: what failed, why, what it changed, what was done and what to do next.

## [kappale] question-2: 
Today you study a real failure. The lesson takes $75\,\text{min}$: $25\,\text{min}$ of input (this part of the page), then $35\,\text{min}$ of work and $15\,\text{min}$ of wrap-up. Engineers do not ask who was to blame. They ask what failed, why it failed and what the people did with the little they had.

## [lista] activities: Today's activities
_Input · $25\,\text{min}$. Your task for this part: in Figure 1, find one step where a check could have stopped the chain, and say which check._
- $7\,\text{min}$: read what happened on Apollo 13 and how a story differs from the record.
- $6\,\text{min}$: read how a crew breathes and how electrical power and energy are shared.
- $6\,\text{min}$: Book Club III in your reading group.
- $6\,\text{min}$: read the five questions of a failure analysis and the energy budget table.

## [lista] concepts: Key concepts
_Six ideas carry the lesson._
- A failure often comes from a chain of small causes, not from one mistake.
- A crew in a closed cabin uses oxygen and breathes out carbon dioxide, so the carbon dioxide must be removed.
- Electrical power $P$ is energy per second. The energy used is $E=Pt$.
- A budget shares a limited energy between systems. Some systems have a minimum and cannot be switched off.
- A reserve is energy kept back in case something goes wrong.
- A story may change facts. Check a claim against a reliable source such as NASA.

## [taulukko] vocabulary: Key vocabulary
| Word | What it means | Example |
| failure | something stops working as planned | The tank failed and the crew lost power. |
| cause | the reason that something happens | One cause was a switch that was not updated. |
| effect | what a cause makes happen | An effect was the loss of electricity. |
| system | parts that work together for one job | The fan is part of the air system. |
| life support | the systems that give the crew air, water and a safe temperature | Life support must keep running. |
| carbon dioxide | the gas that people breathe out | Too much carbon dioxide is dangerous. |
| power | energy transferred each second, in watts | The radio uses $90\,\text{W}$ of power. |
| energy budget | a plan that shares the available energy between systems | The budget gives the heater $130\,\text{W}$. |
| reserve | energy or supplies kept back for trouble | We keep a reserve of $10\,\%$. |
| risk | a chance that something goes wrong, and how bad it would be | The risk of a flat battery is high. |
| adapter | a part that joins two parts of different shapes | The adapter joins a square and a round opening. |
| fact and fiction | what is true and what a story adds | The film is fiction; the NASA report is a record. |

## [teksti] history: What happened on Apollo 13
Apollo 13 was launched on 11 April 1970 and was planned as the third landing on the Moon. Two days later, on 13 April 1970, about $200\,000$ miles (about $320\,000\,\text{km}$) from Earth, an oxygen tank exploded and the second tank failed. The crew lost the normal supply of electricity, light and water in the command module. The landing was cancelled. With about $15\,\text{min}$ of power left in the command module, the crew moved into the lunar module, the part of the spacecraft built for the Moon landing.

The crew and the ground team had to bring the crew back with what was on board. The spacecraft splashed down in the Pacific Ocean on 17 April 1970. NASA calls the mission a “successful failure” because of what was learned from the rescue. Figure 1 shows the chain of events; the table gives the numbers.


## [taulukko] facts: Facts from NASA
_The distance in kilometres is the NASA value in miles times $1.609\,\text{km/mile}$, rounded to two figures._
| Question | NASA's record |
| Launch and splashdown | 11 April 1970 and 17 April 1970 |
| The accident | 13 April 1970, about $200\,000$ miles from Earth (about $320\,000\,\text{km}$): oxygen tank No. 2 exploded and tank No. 1 failed too |
| What was lost | The normal supply of electricity, light and water in the command module; two of three fuel cells, the main source of electricity |
| Where the crew went | The lunar module, built for a lifetime of $45\,\text{h}$; it had to last about $90\,\text{h}$ |
| Energy saving | All systems that were not critical were switched off and the use of energy was cut to one fifth; $20\,\%$ of the lunar module's electrical power was left when it was released before re-entry |
| Carbon dioxide | The lunar module was designed for two people for two days and now carried three people for about four days. The square canisters of the command module did not fit the round openings of the lunar module |
| The fix | The ground team devised a way to join them with plastic bags, cardboard and tape carried on board |
| Cause (review board) | In 1965 the voltage to the tank heaters was raised from $28\,\text{V}$ to $65\,\text{V}$, but the thermostatic switches were not changed. A test on the launch pad overheated the tank. Other warning signs in testing were not followed up |

## [teksti] fiction: Fact or story?
Apollo 13 is also the subject of a famous book and films. Stories shorten events, merge people and change words, because a story needs a plot. A record, such as NASA's pages and the review board's report, tries to say what happened. Book Club III asks you to tell the two apart. Use the NASA record first. If a claim is not in a source you can open, call it “not checked”, not “true”.


## [taulukko] factcheck: Check a claim against the record
_Read each claim and guess the verdict. Then read the record and the verdict._
| Claim in a story | What the record says | Verdict |
| The crew landed on the Moon and then had the accident. | The accident came on the way to the Moon. The landing was cancelled and the crew returned to Earth. | Not true |
| The first words to the ground were “Houston, we have a problem.” | NASA's page gives the words as “Houston, we've had a problem here.” | Close, not exact |
| The carbon dioxide problem was solved with things carried on board. | NASA: the ground team devised the adapter from plastic bags, cardboard and tape that were on board. | True |
| One mistake caused the explosion. | The review board found several causes in a chain: a voltage change, switches not updated, a long test with overheating, and warnings not followed up. | Not true: a chain |

## [teksti] life: Air in a closed cabin
People use oxygen and breathe out carbon dioxide. In a closed cabin the oxygen goes down and the carbon dioxide goes up, so a spacecraft has to supply oxygen and remove carbon dioxide all the time. On Apollo 13 canisters of lithium hydroxide did the removing. NASA's account says that carbon dioxide reached a dangerous level in the lunar module before the canisters of the command module were joined to it. You do not build anything that cleans air today: the model in the challenge is about shape only.


## [teksti] power: Power and energy
Electrical power $P$ is how fast energy is used. The power of a device is the voltage across it times the current through it. The energy that a device uses is its power times the time it runs. A battery holds a limited energy, so the longer the trip, the less power you can use.


## [kappale] power-f1: 
$$P=UI$$

## [kappale] power-f2: 
$$E=Pt$$

## [kappale] power-2: 
Here $U$ is the voltage in volts, $I$ the current in amperes, $P$ the power in watts and $t$ the time. One watt-hour is $1\,\text{Wh}=3600\,\text{J}$ and $1\,\text{kWh}=1000\,\text{Wh}$. Example: a fan of $150\,\text{W}$ that runs for $10\,\text{h}$ uses the energy below.

## [kappale] power-3: 
$$\begin{aligned}E&=Pt\\&=150\,\text{W}\cdot10\,\text{h}\\&=1.5\,\text{kWh}\end{aligned}$$

## [teksti] budget: An energy budget
An energy budget shares the energy of the battery between the systems. First divide the energy by the trip time: this is the greatest average power. Then keep back a reserve and share the rest. You do this yourself in the work part, with an example spacecraft whose numbers are made up for practice. They are not Apollo data.


## [kuva] fig-budget: 
ALT: Two horizontal bars on a power axis from 0 to 1400 watts. The upper bar, all systems at full power, reaches 1400 watts. The lower bar, all systems at minimum power, reaches 480 watts. A dashed vertical line marks the battery limit of 600 watts and a solid line marks 540 watts, the limit with a 10 percent reserve.
CAPTION: Figure 2. The example spacecraft needs $1400\,\text{W}$ if every system runs at full power and $480\,\text{W}$ if every system runs at its minimum. The battery allows $600\,\text{W}$, and $540\,\text{W}$ with a reserve. The numbers are made-up example data.

## [taulukko] frame: The five questions of a failure analysis
_A failure analysis is also a risk assessment: it asks what could fail, how bad it would be and what to protect first. Copy the frame into your notebook. Use it today for Apollo 13 and later for your own project._
| Question | What to write | Example (made-up rover) |
| 1. What failed? | One sentence: what stopped working, and when. | The rover stopped after $8\,\text{s}$ on the ramp. |
| 2. Why did it fail? | The chain of causes, not a person to blame. | The battery was nearly flat after three earlier tests, and the motors need a high current. |
| 3. What did it change? | What could no longer be done, or what became harder. | Two tries were lost and the test was not finished. |
| 4. What was done with what was there? | Resources used, and what was given up. | The team took a fresh battery from the kit and shortened the ramp. |
| 5. What do we do next time? | One change that would stop the same chain. | Measure the battery voltage before every test and write it in the plan. |

## [teksti] bookclub: Book Club III: Science, Technology and Human Decisions
Today is Book Club III. Discuss in your reading group for $6\,\text{min}$. The reading before the lesson is one section of your book; it takes at most about an hour, and you do not need to finish the whole book. The books are not on this site: you read your own copy. If you have not read the section, listen to your group and prepare one question.

Your question: who decides what, when the technology fails, and how sure can they be? Roles as in Lesson 7: Discussion Leader, Science Detective, Vocabulary Explorer, Critical Thinker, Future Innovator.


## [taulukko] bookclub-table: Section and science connection
| Book | Section | Science connection |
| A: Verne, From the Earth to the Moon | Launch and aftermath (the story as written) | Whether the launch method suits people (compare with Lesson 7, Exercise 5) |
| B: Lovell and Kluger, Apollo 13 | The crisis and its solutions | The failure analysis of today |
| C: Weir, The Martian | Later crises and decisions | How plausible one solution is |

## [lista] bookclub-questions: Book Club III questions
_You have $6\,\text{min}$, so choose two of the questions. Use your role from the list of your group. Take the next role, so that nobody has the same role twice in a row._
- What is the biggest technical problem in your section, and what is the chain of causes behind it?
- Find one decision made with too little information. What did the people know, and what did they guess?
- Which claim in your section can you check with a source or a calculation, and which part is story?
- Critical thinking: how plausible is one solution in your book? What would you need to know to be sure?
- Write one sentence in your Mission Log: what did the book show you about science and human decisions?

## [taulukko] language: English for a failure analysis
_Use these frames in your analysis._
| Purpose | Frame |
| Name the failure | “The failure was … .” |
| Give the cause | “The cause was … . Because of this, … .” |
| Say what it changed | “As a result, we could not … .” |
| Say what was done | “We only had …, so we … .” |
| Say what you do next time | “Next time we will … because … .” |
| Say you are not sure | “We do not know yet whether … , so we decided to … .” |

## [lista] work-activities: Today's activities, part 2: work
_Work · $35\,\text{min}$. Your task for this part: keep the air, the navigation, the radio and the cooling running to the end of the trip, and join a square part to a round part with a few materials._
- $15\,\text{min}$: energy budget. Fill the table so that the systems fit the battery.
- $20\,\text{min}$, no longer: adapter model. Sketch, build, test and improve.

## [teksti] predict: Predict first
Before you open the table, write two sentences in your notebook: which system will you cut first, and which one will you never cut? Add one number, for example how many watts you think will be left after the minimums.


## [teksti] budget-intro: Energy budget challenge
This is a calculation table, not a simulation. The example spacecraft is on its battery only: $E=36\,\text{kWh}$ for a trip of $t=60\,\text{h}$. Each system has a full power and a minimum power. Choose a power for every system, from its minimum up to its full power, so that the total stays inside the budget.


## [taulukko] budget-table: Systems of the example spacecraft
| System | Full power | Minimum | Why that minimum |
| Air fan and carbon dioxide removal | $150\,\text{W}$ | $150\,\text{W}$ | The crew must breathe. The fan cannot run slower. |
| Navigation computer | $120\,\text{W}$ | $60\,\text{W}$ | The way home must be calculated. |
| Radio | $90\,\text{W}$ | $30\,\text{W}$ | The crew must talk with the ground. |
| Cooling pump for electronics | $130\,\text{W}$ | $80\,\text{W}$ | The equipment overheats without it. |
| Cabin heater | $400\,\text{W}$ | $100\,\text{W}$ | The crew and the water pipes must not freeze. |
| Lights | $60\,\text{W}$ | $10\,\text{W}$ | One light to read the displays. |
| Science instruments | $200\,\text{W}$ | $0\,\text{W}$ | Nothing here is needed to get home. |
| Food and water heater | $250\,\text{W}$ | $50\,\text{W}$ | A little warm water is needed. |

## [lista] budget-steps: Steps of the budget
_Work in your notebook and write every step with units._
- Calculate the greatest average power: $P_\text{max}=E/t$.
- Keep a reserve of $10\,\%$: $P_\text{budget}=0.90\,P_\text{max}$.
- Add the minimum column. This is the least power that keeps the crew safe. If it is larger than the budget, the plan cannot work.
- Subtract: spare power $=$ budget $-$ minimum total.
- Spend the spare power. Give some systems more than their minimum and write a reason in the table below.
- Check: the total of your column is not larger than $P_\text{budget}$. Then calculate $E=Pt$ for your plan.

## [taulukko] budget-record: Your budget
| System | Chosen power | Reason in one sentence |
| Air fan and carbon dioxide removal |  |  |
| Navigation computer |  |  |
| Radio |  |  |
| Cooling pump for electronics |  |  |
| Cabin heater |  |  |
| Lights |  |  |
| Science instruments |  |  |
| Food and water heater |  |  |
| Total |  |  |

## [avattava] sol-budget: Show a model budget and the answer to the event card
## [teksti] : 
Given: $E=36\,\text{kWh}$, $t=60\,\text{h}$ and the table. Asked: a plan with the total power not above the budget.

Principle: the battery limit is energy divided by time, and a reserve of $10\,\%$ is kept back. Units: $36\,\text{kWh}=36\,000\,\text{Wh}$.


## [kappale] : 
$$\begin{aligned}P_\text{max}&=\frac{E}{t}\\&=\frac{36\,000\,\text{Wh}}{60\,\text{h}}\\&=600\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}P_\text{budget}&=0.90\,P_\text{max}\\&=0.90\cdot600\,\text{W}\\&=540\,\text{W}\end{aligned}$$

## [teksti] : 
The minimums add up as below. The spare power is $540\,\text{W}-480\,\text{W}=60\,\text{W}$. One possible plan spends it on warmth: heater $130\,\text{W}$ ($+30\,\text{W}$) and food and water heater $80\,\text{W}$ ($+30\,\text{W}$). The total of that plan follows after the minimums.


## [kappale] : 
$$\begin{aligned}P_\text{min}&=(150+60+30+80)\,\text{W}\\&\quad+(100+10+0+50)\,\text{W}\\&=480\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}P_\text{plan}&=(150+60+30+80)\,\text{W}\\&\quad+(130+10+0+80)\,\text{W}\\&=540\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}E_\text{plan}&=Pt\\&=540\,\text{W}\cdot60\,\text{h}\\&=32\,400\,\text{Wh}=32.4\,\text{kWh}\end{aligned}$$

## [teksti] : 
The reserve is $36\,\text{kWh}-32.4\,\text{kWh}=3.6\,\text{kWh}$, which is $10\,\%$ of the battery. Other plans are also correct if the total is $540\,\text{W}$ or less and no system is below its minimum.

Event card (the fault comes at the start of the trip): the battery has $24\,\text{kWh}$ left. The new greatest average power is $400\,\text{W}$ and the budget is $360\,\text{W}$, as the rows below show. This is below the minimum total of $480\,\text{W}$, so no plan fits. Two changes: make the trip shorter (the last row gives the longest trip at the minimum power with the reserve) or accept a lower minimum, for example a colder cabin, which costs comfort and safety margin.


## [kappale] : 
$$\begin{aligned}P_\text{max}&=\frac{24\,\text{kWh}}{60\,\text{h}}\\&=0.40\,\text{kW}=400\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}P_\text{budget}&=0.90\cdot400\,\text{W}\\&=360\,\text{W}<480\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}t&=\frac{0.90\,E}{P_\text{min}}\\&=\frac{0.90\cdot24\,\text{kWh}}{0.480\,\text{kW}}\\&=45\,\text{h}\end{aligned}$$

## [teksti] : 
Answer: the shorter trip is $45\,\text{h}$. Check: the energy used at the minimum power equals $90\,\%$ of the $24\,\text{kWh}$ that is left:


## [kappale] : 
$$\begin{aligned}E_\text{used}&=0.480\,\text{kW}\cdot45\,\text{h}\\&=21.6\,\text{kWh}\\0.90\,E&=0.90\cdot24\,\text{kWh}\\&=21.6\,\text{kWh}\end{aligned}$$


## [teksti] read-budget: What does the budget show?
Write two sentences. First, which systems were kept at their minimum and why. Second, what the reserve is for. If you could add one thing to the spacecraft to make the budget easier, what would it be, and what would it cost? Then open the model budget and compare it with your own. Figure 2, below the model, shows the same numbers on one axis.


## [lista] further: Go further (optional)
_If you finish early, choose one._
- Event card: at the start of the trip a fault removes $12\,\text{kWh}$ of the battery's $36\,\text{kWh}$. Calculate the new greatest average power and the new budget with a reserve. Does even the minimum fit? If not, name two things you could change, and what each costs. The model budget answers this too. NASA's account says that on Apollo 13 all systems that were not critical were switched off and the use of energy was cut to one fifth.
- Find a plan that keeps the cabin warmer and the radio faster. Which system do you cut to pay for it?
- Write down one thing in your own project that has a limited battery or time, and one system you could never switch off.

## [teksti] challenge: Engineering challenge: an adapter model
The carbon dioxide problem of Apollo 13 was a problem of shape. A square canister had to be joined to a round opening, and only the materials on board were allowed. You build a small model of that kind of adapter from a few materials in $20\,\text{min}$. This is a mechanical modelling task. The model does not clean air and nobody breathes through it. It tests only the shape and the strength of the joints.


## [kuva] fig-adapter: 
ALT: A square part on the left, a pink adapter that narrows to the right, and a round part on the right with a ring-shaped opening. Labels: square, side a; adapter; round, d.
CAPTION: Figure 3. The task: one adapter joins a square part (side $a$) and a round part (diameter $d$). Drawn for this course.

## [lista] adapter-materials: What you need
_Your teacher may change the sizes and the materials._
- Prepared by your teacher before the lesson: a square part, a card frame with a side of $a=8.0\,\text{cm}$ and a round part: a card tube or a cup with a diameter of $d=5.0\,\text{cm}$. These sizes are an example; your teacher gives the real ones. Write them on your sketch.
- The only materials for the adapter: two sheets of A4 paper, one piece of thin card (A5), one clean plastic bag, $50\,\text{cm}$ of tape for the adapter, extra tape for the string and the frame, and scissors.
- A mass of $100\,\text{g}$ on a string, and a notebook. The string is taped to the round part, so the mass hangs down while the square frame is held up (taped to the edge of a table or held by a partner).
- A phone torch for the harder joint test (optional).

## [lista] safety: Safety first
_Read this before you build._
- Nobody breathes through the model, holds it to the face or puts it near the mouth or nose. It is a model of a shape only.
- No chemicals, no real filters and no heat. Use only the materials of the list.
- Use scissors with care and cut away from your hand. Close them when you put them down.
- Hang the $100\,\text{g}$ mass low over a table, and keep feet and faces clear of it.
- Follow the safety rules of your school. If you are not sure, ask before you start.

## [taulukko] challenge-criteria: What a good adapter model shows
| Part | Good evidence |
| Fit | The adapter joins the square part and the round part and stays joined without you holding it |
| Strength | The model holds the $100\,\text{g}$ mass for $10\,\text{s}$ in three tries out of three |
| Joints | No open gap in the joints that you can see in good light. A harder test: no light from a phone torch shows through them in a dim place |
| Limits | Only the listed materials are used, and the work took no more than $20\,\text{min}$ |
| Record | A sketch with sizes before the build, and a note of what failed and what you changed |

## [kappale] weight-f: 
$$W=mg$$

## [kappale] weight-2: 
The weight $W$ of the mass $m=0.100\,\text{kg}$ follows, with the MAFY value of $g$. The joints must carry about $1\,\text{N}$.

## [kappale] weight-3: 
$$\begin{aligned}W&=mg\\&=0.100\,\text{kg}\cdot9.81\,\text{m/s}^2\\&=0.981\,\text{N}\end{aligned}$$

## [lista] challenge-steps: Challenge steps
_The challenge is capped at $20\,\text{min}$. A model that fails is useful, because it tells you what to change._
- $5\,\text{min}$: write down which joint you think will fail first. Then draw a sketch with the sizes.
- $10\,\text{min}$: build the adapter from the listed materials.
- $3\,\text{min}$: test it. Check the fit and the joints, and try three times with the $100\,\text{g}$ mass. Write what failed.
- $2\,\text{min}$: change one thing and test again. If the time is over, stop and write what you would change.

## [teksti] ex1: Exercise 1 · Level 1
_Write your work in your notebook, symbols first and then numbers with units. Open a solution only after you have tried._
The radio of the example spacecraft uses $90\,\text{W}$. How much energy does it use in $60\,\text{h}$? Give the answer in kilowatt-hours.


## [avattava] sol-ex1: Show solution to exercise 1
## [teksti] : 
Given: $P=90\,\text{W}$ and $t=60\,\text{h}$. Asked: the energy $E$ in $\text{kWh}$.

Principle: the energy used is the power times the time. Units: $1\,\text{kWh}=1000\,\text{Wh}$.


## [kappale] : 
$$\begin{aligned}E&=Pt\\&=90\,\text{W}\cdot60\,\text{h}\\&=5400\,\text{Wh}=5.4\,\text{kWh}\end{aligned}$$

## [teksti] : 
Answer: $5.4\,\text{kWh}$. Check: $5.4\,\text{kWh}$ is about $15\,\%$ of the $36\,\text{kWh}$ battery, and $90\,\text{W}$ is about $15\,\%$ of $600\,\text{W}$.



## [teksti] ex2: Exercise 2 · Level 1
NASA gives the distance of Apollo 13 from Earth at the accident as about $200\,000$ miles. One mile is $1.609\,\text{km}$. What is the distance in kilometres?


## [avattava] sol-ex2: Show solution to exercise 2
## [teksti] : 
Given: $s=200\,000$ miles and $1\,\text{mile}=1.609\,\text{km}$. Asked: $s$ in kilometres.

Principle: multiply by the number of kilometres in one mile.


## [kappale] : 
$$\begin{aligned}s&=200\,000\cdot1.609\,\text{km}\\&=321\,800\,\text{km}\\&\approx3.2\cdot10^{5}\,\text{km}\end{aligned}$$

## [teksti] : 
Answer: about $3.2\cdot10^5\,\text{km}$, two significant figures because NASA says “about”. Check: a mile is longer than a kilometre, so the answer in kilometres must be larger than $200\,000$.



## [teksti] ex3: Exercise 3 · Level 2
The example spacecraft makes a faster trip of $45\,\text{h}$ on the full battery of $36\,\text{kWh}$. Keep a reserve of $10\,\%$. What is the budget, and how much spare power is left after the minimum total of $480\,\text{W}$?


## [avattava] sol-ex3: Show solution to exercise 3
## [teksti] : 
Given: $E=36\,\text{kWh}$, $t=45\,\text{h}$, reserve $10\,\%$ and the minimum total $480\,\text{W}$. Asked: $P_\text{budget}$ and the spare power.

Principle: the greatest average power is $E/t$. The budget keeps $90\,\%$ of it.


## [kappale] : 
$$\begin{aligned}P_\text{budget}&=0.90\,\frac{E}{t}\\&=0.90\cdot\frac{36\,000\,\text{Wh}}{45\,\text{h}}\\&=0.90\cdot800\,\text{W}\\&=720\,\text{W}\end{aligned}$$

## [kappale] : 
$$\begin{aligned}P_\text{spare}&=P_\text{budget}-P_\text{min}\\&=720\,\text{W}-480\,\text{W}\\&=240\,\text{W}\end{aligned}$$

## [teksti] : 
Answer: the budget is $720\,\text{W}$ and the spare power is $240\,\text{W}$. Check: a shorter trip allows more power, and $720\,\text{W}$ is more than the $540\,\text{W}$ of the $60\,\text{h}$ trip.



## [teksti] ex4: Exercise 4 · Level 2
An example cabin heater uses $120\,\text{W}$ on a supply of $28\,\text{V}$. What current does it take?


## [avattava] sol-ex4: Show solution to exercise 4
## [teksti] : 
Given: $P=120\,\text{W}$ and $U=28\,\text{V}$. Asked: the current $I$.

Principle: the power is the voltage times the current. Solve for the current first.


## [kappale] : 
$$\begin{aligned}I&=\frac{P}{U}\\&=\frac{120\,\text{W}}{28\,\text{V}}\\&=4.3\,\text{A}\end{aligned}$$

## [teksti] : 
Answer: $4.3\,\text{A}$ (two significant figures, as $120\,\text{W}$ and $28\,\text{V}$ are given to two or three). Check: $4.3\,\text{A}\cdot28\,\text{V}=120\,\text{W}$.



## [teksti] ex5: Exercise 5 · Level 3
The heater of Exercise 4 has a fixed resistance. It gives $120\,\text{W}$ on $28\,\text{V}$. NASA's report says that in 1965 the voltage of the tank heaters was raised from $28\,\text{V}$ to $65\,\text{V}$ while the switches were not changed. For this example heater, find the power at $65\,\text{V}$ and say why a switch made for the old voltage is a risk. Use $P=U^2/R$, which follows from $P=UI$ and Ohm's law. This heater is an example, not the real Apollo heater.


## [avattava] sol-ex5: Show solution to exercise 5
## [teksti] : 
Given: $P_1=120\,\text{W}$ at $U_1=28\,\text{V}$, and $U_2=65\,\text{V}$. Asked: $P_2$ at the same resistance $R$.

Principle: for a fixed resistance, $P=U^2/R$, so the power grows with the square of the voltage. Solve with the ratio first.


## [kappale] : 
$$\begin{aligned}\frac{P_2}{P_1}&=\left(\frac{U_2}{U_1}\right)^2\\P_2&=P_1\left(\frac{U_2}{U_1}\right)^2\\&=120\,\text{W}\cdot\left(\frac{65\,\text{V}}{28\,\text{V}}\right)^2\\&=120\,\text{W}\cdot5.39\\&=6.5\cdot10^{2}\,\text{W}\end{aligned}$$

## [teksti] : 
Answer: about $6.5\cdot10^2\,\text{W}$, more than five times the power. Check: $65/28\approx2.3$ and $2.3^2\approx5.4$. NASA's report says that the switches, made for the lower voltage, started to open at $65\,\text{V}$ and were probably welded shut, so the heater could not be cut off while it gave much more heat than before. This is why a change in one part needs a check of every part that depends on it.



## [teksti] ex6: Exercise 6 · Level 2
Use the five questions to analyse this made-up failure. A team's data logger was planned to record for $8\,\text{h}$ on $4$ batteries. It stopped after $3\,\text{h}$. The team had used the batteries in an earlier test and did not measure them before this one. Write the five answers.


## [avattava] sol-ex6: Show solution to exercise 6
## [teksti] : 
Principle: the frame asks for the failure, the chain of causes, the effect, what was done with what was there and one change for next time. A model answer:

1. What failed? The logger stopped after $3\,\text{h}$, not $8\,\text{h}$.

2. Why? The batteries were already partly used in an earlier test, and the team did not measure them. Cause chain: earlier use, no check, a shorter run.

3. What did it change? The record of the last $5\,\text{h}$ is missing, so the data does not cover the whole $8\,\text{h}$.

4. What was done with what was there? The team has the three hours of data and a note of the time when it stopped; it can use that part.

5. Next time: measure the battery voltage before the run and use new batteries for a long run.

Check: each answer is one sentence, names a cause and not a person, and the last answer would stop the same chain.



## [lista] wrapup: Wrap-up: Mission Failure Analysis and Mission Log
_$12\,\text{min}$, then the check yourself ($3\,\text{min}$). Write in your notebook. Nothing on this page saves or sends what you write. Keep your budget table, the adapter sketch and the analysis with your project documents._
- $8\,\text{min}$: Mission Failure Analysis (the five questions), written about Apollo 13 with Figure 1 in front of you. Use one sentence for each question.
- $4\,\text{min}$: Mission Log entry, your own notes in your notebook: what did I learn about failure, limited energy and decisions today? Two or three sentences. If there is time, add one sentence that links to a failure in your own project, for example from Lesson 8.

## [lista] exit: Check yourself
_Answer in your notebook in one sentence each, then open the answers ($3\,\text{min}$)._
- Why must carbon dioxide be removed from a closed cabin?
- A fan uses $150\,\text{W}$ for $10\,\text{h}$. How much energy is that, in kilowatt-hours?
- Why does an energy budget keep a reserve?

## [avattava] sol-check: Show answers to the check questions
## [teksti] : 
1. People breathe out carbon dioxide. In a closed cabin it builds up and becomes dangerous, so it has to be taken out of the air all the time.

2. $E=Pt$:


## [kappale] : 
$$\begin{aligned}E&=150\,\text{W}\cdot10\,\text{h}\\&=1500\,\text{Wh}\\&=1.5\,\text{kWh}\end{aligned}$$

## [teksti] : 
3. Something can go wrong that you did not plan for, such as a fault or a longer trip. The reserve gives time and energy to deal with it.



## [teksti] project: How this lesson feeds your project
The Mission Failure Analysis fits your Mission Project: the five questions turn a failed test into evidence of what you learned and changed. The idea of a budget can help you with a battery, a time or a materials limit in your own build. Book Club III is the third of four milestones. The next one is in Lesson 13.


## [teksti] next: Next steps
In Lesson 11 you ask who needs your solution and why. Bring your project and one sentence about who could use it.


## [linkit] sources: Sources
_All Apollo 13 facts in the text and in the exercises are read from these NASA pages. The example spacecraft's numbers, the rover and the data logger are made-up example data for practice. The weight formula uses the MAFY value $g=9.81\,\text{m/s}^2$. The relations $P=UI$ and $E=Pt$ are standard school physics. The sizes of the adapter parts are an example._
- NASA: Apollo 13 Mission Details https://www.nasa.gov/missions/apollo/apollo-13-mission-details/
- NASA: Apollo 13, The Successful Failure https://www.nasa.gov/missions/apollo/apollo-13-the-successful-failure/
- NASA: The Hard-won Triumph of the Apollo 13 Mission, 45 Years Later https://www.nasa.gov/missions/apollo/the-hard-won-triumph-of-the-apollo-13-mission-45-years-later/
