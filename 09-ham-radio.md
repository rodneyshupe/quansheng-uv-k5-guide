# 09 · Getting into Ham Radio

The UV-K5 is a capable **2 m / 70 cm FM** ham handheld. It's an inexpensive way to get on the air once you're licensed.

## Step 1: get licensed

You **must** be licensed to transmit on amateur bands. Listening needs no licence.

### United States (FCC)
| Licence | Exam | Privileges |
|---------|------|-----------|
| **Technician** | 35 questions, pass 26 | All VHF/UHF (everything the UV-K5 does), limited HF |
| General | 35 questions | Most HF |
| Amateur Extra | 50 questions | Everything |

- Exams are given by **Volunteer Examiners (VEs)**: ARRL VEC, **Laurel VEC**, GLAARG, W5YI and others. Many offer **online/remote** sessions. The fee is usually $0–15, plus the **FCC $35 application fee**.
- You need an **FCC Registration Number (FRN)** from the FCC CORES system before the exam.
- The **question pools rotate every 4 years**. Make sure your study material matches the pool that's current on your exam date.

### Canada (ISED)
| Qualification | Privileges |
|---------------|-----------|
| **Basic** (≥70%) | VHF/UHF and above (everything the UV-K5 does) |
| **Basic with Honours** (≥80%) | Adds **all HF bands** |
| Advanced | Higher power, build transmitters, repeaters |
| Morse (5 wpm) | Historical add-on; no longer required for HF if you have Honours |

- 100 multiple-choice questions from a public bank. Done with an accredited examiner (many local clubs and RAC). Free or low cost.

### Elsewhere
- **UK:** Foundation → Intermediate → Full (Ofcom / RSGB exams)
- **Australia:** Foundation / Standard / Advanced (ACMA / WIA)

### Study resources
| Resource | Type |
|----------|------|
| **HamStudy.org** | Free flashcards and practice exams (US). The most popular. |
| **ExamTools / ARRL practice exams** | Practice exams |
| **Ham Radio Crash Course**, **Ham Radio 2.0** (YouTube) | Videos |
| **ARRL Ham Radio License Manual** | Book |
| **ISED Amateur Radio Exam Generator** | Official Canadian practice exams and question bank |
| **Coax Publications** (Canada) | Basic study guide |
| Local **ham club** | Mentors ("Elmers"), exam sessions, nets |

> 💡 Study on HamStudy for about 1–2 weeks. Book the exam when you're scoring **85%+** on practice tests.

## Step 2: program local repeaters

1. Find repeaters: **RepeaterBook.com** (or the app), or import with CHIRP ([03](03-programming-chirp.md)).
2. Each repeater needs:
   - **Output frequency** (what you listen to)
   - **Offset** (2 m: ±0.600 MHz; 70 cm: ±5.000 MHz in North America)
   - **CTCSS tone** (e.g. 100.0 Hz) for **TX** (T-CTCS)
3. Set power to the **lowest that reaches the repeater**.

## Step 3: listen first

Listen to local repeaters and **nets** (scheduled on-air meetings) for a week. You'll learn:
- Etiquette and pacing ("pause between overs")
- Phonetic alphabet (Alpha, Bravo, Charlie…)
- How check-ins work

## Step 4: your first contact

On a repeater:
> "*\<your callsign\>* listening."
> or answer a CQ / check into a net when it asks for check-ins.

On simplex (no repeater):
- **146.520 MHz** (2 m national simplex calling, US/Canada)
- **446.000 MHz** (70 cm national simplex calling)

**Rules of thumb:**
- Say your **callsign** at least every 10 minutes and at the end of a contact (US rule; Canada is similar).
- **Listen before you transmit.** Make sure the frequency isn't in use.
- Hold PTT, wait **half a second**, then talk. Repeaters need a moment to key up.
- No music, no encrypted content, no business use.

## Step 5: grow

| Next step | Why |
|-----------|-----|
| Join a **local club** | Mentors, events, equipment loans |
| **ARES / CANWARN / SKYWARN / emergency comms** | Public service, weather spotting |
| **Field Day** (late June) | The biggest annual on-air event; great for beginners |
| **Parks on the Air (POTA)** / **SOTA** | Portable operating from parks/summits |
| **APRS**, **digital modes** | Needs other gear, but a natural next step |
| **HF** (General / Basic+Honours) | Worldwide contacts. Needs an HF rig. |
| **Satellites** | FM birds (e.g. SO-50) are reachable with a HT + handheld Yagi. The UV-K5 *can* work with some patience (full-duplex is not possible on it). |

## Things the UV-K5 **must not** be used for

| Service | Why not |
|---------|---------|
| **GMRS** (US) | Needs a Part 95E-certified radio. The UV-K5 isn't. |
| **FRS** | Needs a Part 95B-certified radio with a fixed antenna. Channel list and caveats: [11](11-frequency-reference.md#licence-free-frs-462467-mhz) |
| **Marine / Aviation** | Needs type-approved equipment (+ operator licence) |
| **Business / public safety** | Needs certified equipment and a licence for that frequency |

Custom firmware "TX unlock" doesn't change any of this. See [04](04-custom-firmware.md#tx-unlock-read-this).
