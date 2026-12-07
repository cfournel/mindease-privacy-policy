# -*- coding: utf-8 -*-
"""Copy for the Onira site, one entry per language.

Adding a language means adding one key here and rerunning `python3 build.py`;
the templates, hreflang alternates and sitemap follow automatically. Keep the
`THEMES` keys identical across languages — the alternate links are matched on
them, not on the slugs.
"""

SITE = {
    "origin": "https://onirahypno.com",
    "play": "https://play.google.com/store/apps/details?id=com.oytaub.mindease",
    "email": "support@onirahypno.com",
    "updated": "2026-08-29",
    # Google Search Console verification token for a "URL prefix" property — the
    # content= value of the google-site-verification meta tag it hands you. Leave
    # empty if the property is verified by DNS TXT record instead (preferred: a
    # domain property covers every subdomain and both schemes, and cannot be lost
    # by a template change).
    "search_console": "",
    # Directory and launch-site badges, rendered in every page footer by
    # build.py. They are reciprocal links: those sites link here, these link
    # back. Intrinsic width/height are the DISPLAYED size, so the footer never
    # reflows as they load (the PeerPush artwork is 680x130 and is shown at
    # half). Remote images by necessity -- PeerPush's badge shows a live
    # rating, and a self-hosted copy would freeze it.
    "badges": [
        {"href": "https://www.producthunt.com/products/onira-self-hypnosis"
                 "?embed=true&utm_source=badge-featured&utm_medium=badge"
                 "&utm_campaign=badge-onira-self-hypnosis",
         "src": "https://api.producthunt.com/widgets/embed-image/v1/featured.svg"
                "?post_id=1244605&theme=light&t=1789720917170",
         "alt": "Onira - Self-Hypnosis on Product Hunt",
         "width": 250, "height": 54},
        {"href": "https://peerpush.com/p/onira",
         "src": "https://peerpush.com/p/onira/rating-badge.png",
         "alt": "Onira rating on PeerPush",
         "width": 340, "height": 65},
    ],
}

# Order used for nav cards and the sitemap. A theme does not have to exist in
# every language: search demand differs by market, and a page is only worth
# having where people actually look for it. `build.py` derives each theme's
# hreflang set from the languages that publish it.
THEMES = ["anxiety", "sleep", "power_nap", "confidence", "stage_fright", "stress", "smoking", "focus",
          "sport", "weight", "fear", "letting_go", "learning", "exams", "motivation", "habits",
          "pain", "ibs", "emotional_recovery", "mental_reset",
          "anger", "burnout", "night_waking", "rumination"]

# ---------------------------------------------------------------- English ----

EN = {
    "code": "en",
    "label": "EN",
    "name": "English",
    "base": "",                 # site root
    "theme_dir": "hypnosis",
    "privacy_slug": "privacy",
    "ui": {
        "home_name": "Onira",
        "home_crumb": "Home",
        "badge_alt": "Get it on Google Play",
        "cta_note": "Free, no account, no subscription. One-time purchase to remove ads.",
        "how_title": "How Onira builds your session",
        "how_steps": [
            "You pick a theme and, if you want, type a sentence or two about what is actually going on.",
            "An AI model writes the script — induction, deepening, imagery, suggestions, anchoring, then a clear return to full alertness. It can run entirely on your phone, offline, or on Onira Cloud if you prefer.",
            "Narration starts as soon as the opening is ready and the rest keeps writing while you listen, so a full 15 to 30 minute session begins in seconds.",
            "Keep a session you liked and replay the exact same narration whenever you want.",
        ],
        "works_title": "What a session works on",
        "expect_title": "What to expect",
        "faq_title": "Common questions",
        "privacy_title": "Private by design",
        "privacy_body": "Everything can stay on your phone, [if your phone can run the model](/guides/which-phones-can-run-onira-offline/): "
                        "Onira runs it on the device, offline, and then the theme you pick, the words you type and the session you "
                        "receive are never uploaded. If you prefer, Onira Cloud writes the session on "
                        "Onira's own server instead, only after you agree, and the text is not stored. "
                        "Either way there is no account.",
        "privacy_link": "Read the full privacy policy",
        "safety_title": "Not a medical treatment",
        "safety_body": "Onira is a relaxation and self-hypnosis tool. It is not therapy, not medical "
                       "or psychiatric advice, and not a substitute for professional care or emergency "
                       "services. If you are in distress or in danger, contact a local crisis line or "
                       "emergency number.",
        "related_title": "Other themes",
        "foot_tag": "Onira — hypnotherapy sessions written for you, even fully offline.",
        "foot_privacy": "Privacy policy",
        "foot_play": "Google Play",
        "head_cta": "Get the app",
        "langs_label": "Language",
        "features": ["Writes a personal self-hypnosis session around what you type", "Narrated aloud, 15 to 30 minutes", "Can run fully offline, on the device", "Themes for sleep, anxiety, stress, confidence and more", "Free, no account"],
        "screens_title": "Inside the app",
        # (asset key, alt text, caption). "privacy" resolves to the localised file.
        "screens": [
            ("home", "Onira's home screen in the evening: a night sky, a sleep session suggested, the themes as coloured tiles",
             "In the evening, the app turns to night and suggests a sleep session."),
            ("day", "Onira's home screen in the morning, in dawn colours",
             "The colours follow your day: dawn, clear sky, night."),
            ("custom", "The My session screen with a sentence typed",
             "Say what is going on in your own words."),
            ("session", "A session playing, with its phase indicator",
             "The session narrates itself, from induction to a clear return."),
            ("privacy", "Nothing leaves the phone without your OK",
             "No account. On the device it works offline; Onira Cloud only if you agree."),
        ],
    },
    "home": {
        "news_title": "New in Onira 0.18",
        "news": [
            "Onira now speaks Brazilian Portuguese and German, with its own hypnosis voice in each: soft and slow, it changes tone as the session deepens.",
            "On first launch the app now starts in your phone's language.",
        ],
        "title": "Onira — Self-Hypnosis Sessions Written for You",
        "desc": "Onira writes a personal hypnosis session on your phone and narrates it aloud — "
                "sleep, anxiety, stress, confidence, focus. It can run fully offline.",
        "h1": "Self-hypnosis sessions written for you, on your phone",
        "lede": "Most hypnosis apps hand you the same recording as everyone else. Onira writes a "
                "session for your situation, in the moment, with an AI model that can run entirely on "
                "your device — then narrates it aloud while you close your eyes.",
        "intro": [
            "Guided hypnosis works best when the words match what you are actually carrying. A "
            "recording made for a general audience has to stay vague; a session written around the "
            "sentence you just typed can name the thing keeping you awake, and build the imagery "
            "around it.",
            "That is the whole idea behind Onira. You choose a theme, add as much or as little "
            "detail as you like, and a small open-weight language model on your phone writes a "
            "complete script following the classical arc of a hypnotherapy session.",
        ],
        "themes_title": "Choose a theme",
    },
    "themes": {
        "anxiety": {
            "slug": "anxiety",
            "nav": "Anxiety",
            "card": "Loosen the grip of anxious thinking and settle the body.",
            "title": "Self-Hypnosis for Anxiety — Written for You | Onira",
            "desc": "Guided self-hypnosis for anxiety, written on your phone around what you are "
                    "actually anxious about, and narrated aloud. Private, free, no subscription.",
            "h1": "Self-hypnosis for anxiety",
            "lede": "A guided session that slows the body first, then works on the anxious thought "
                    "itself — written around what you are actually worried about.",
            "why_title": "Why hypnosis helps with anxiety",
            "why": [
                "Anxiety keeps two systems busy at once: a body braced for something, and a mind "
                "rehearsing it. Guided hypnosis addresses the first directly — slow, paced language "
                "and steady breathing shift you out of the alert state — which is what makes the "
                "second easier to loosen.",
                "In that settled state, suggestion lands differently. Instead of arguing with an "
                "anxious thought, a session offers a calmer version of the same scene and lets you "
                "rehearse it, so the next time it comes up it carries less charge.",
            ],
            "works_on": [
                "Physical tension — jaw, shoulders, chest, stomach — released stage by stage.",
                "The loop of anticipating what might go wrong, replaced with a rehearsed calm response.",
                "An anchor you can use later: a breath, a word, or a gesture that recalls the session's state.",
                "A specific worry, if you type one in — an interview, a flight, a conversation you are dreading.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes. You stay aware throughout — hypnosis is "
                      "focused attention, not sleep or unconsciousness — and the session always closes "
                      "with a deliberate return to full alertness. Most people use headphones, sitting "
                      "or lying somewhere they will not be interrupted.",
            "faq": [
                ("Does self-hypnosis actually work for anxiety?",
                 "Guided relaxation and suggestion are widely used as a self-help tool for everyday "
                 "anxiety and stress, and many people find them calming. Onira is a relaxation tool, "
                 "not a treatment for an anxiety disorder — that is something to discuss with a "
                 "clinician."),
                ("Can I do this at bedtime?",
                 "Yes, though the session ends by bringing you back to alertness. If your goal is to "
                 "fall asleep, the sleep theme is written for that instead."),
                ("Do I have to type anything personal?",
                 "No. The theme alone is enough. If you do type something, it can stay on your phone: "
                 "with the on-device model nothing is uploaded. With Onira Cloud, only if you "
                 "agree, it is sent to write the session and is not stored."),
            ],
        },
        "sleep": {
            "slug": "sleep",
            "nav": "Sleep",
            "card": "Wind down a busy mind and let sleep arrive on its own.",
            "title": "Self-Hypnosis for Sleep — A Session Written for You | Onira",
            "desc": "Self-hypnotherapy for sleep, written on your phone around what is keeping you "
                    "awake and narrated aloud. It can run fully offline, on the device.",
            "h1": "Self-hypnosis for sleep",
            "lede": "A slow, low-stimulation session for the moment you are in bed and your mind will "
                    "not stop working.",
            "why_title": "Why hypnosis helps with sleep",
            "why": [
                "Trouble falling asleep is rarely about tiredness. It is usually a mind that is still "
                "running — replaying the day, planning tomorrow, checking whether sleep is coming yet. "
                "A guided session gives that attention somewhere gentle to go, which is exactly the "
                "condition sleep needs.",
                "The pacing does most of the work: sentences get slower and softer, imagery gets less "
                "detailed, and there is nothing to decide or follow closely. Many people stop listening "
                "consciously well before the session ends, which is the intended outcome.",
            ],
            "works_on": [
                "Progressive physical release, from the feet upward, so the body stops holding the day.",
                "The habit of monitoring whether you are asleep yet — replaced with something undemanding to follow.",
                "Repetitive, slowing imagery: descending stairs, drifting water, a long quiet corridor.",
                "A specific reason you are awake, if you type it in — a deadline, a conversation, a 3 a.m. habit.",
            ],
            "expect": "Set the volume low and let the session play. It runs 15 to 30 minutes; there is "
                      "no need to stay awake to the end, and nothing to do if you drift off. If a session "
                      "works well for you, save it and replay the same narration each night.",
            "faq": [
                ("Will it wake me up at the end?",
                 "Sleep sessions are written to fade rather than rouse you. If you want a clear return "
                 "to alertness, use one of the daytime themes instead. For a nap, the "
                 "[power nap](/hypnosis/power-nap/) wakes you after about twenty minutes."),
                ("Can I use it every night?",
                 "Yes. Saved sessions replay identically, and familiarity tends to help — the same "
                 "narration becomes a cue that it is time to sleep."),
                ("Does it need an internet connection?",
                 "Not if sessions are written on your phone: the AI model is downloaded once, then "
                 "sessions are generated and narrated entirely offline. Onira Cloud, the other "
                 "option, needs a connection."),
            ],
        },
        "confidence": {
            "slug": "confidence",
            "nav": "Confidence",
            "card": "Rehearse being the version of yourself you already know how to be.",
            "title": "Self-Hypnosis for Confidence and Self-Esteem | Onira",
            "desc": "Guided self-hypnosis for confidence, written on your phone around the situation "
                    "you actually face, and narrated aloud. Private and free.",
            "h1": "Self-hypnosis for confidence",
            "lede": "A session built on rehearsal: seeing yourself handle the thing well, in enough "
                    "detail that it stops feeling hypothetical.",
            "why_title": "Why hypnosis helps with confidence",
            "why": [
                "Confidence is rarely missing in general — it goes missing in specific situations. "
                "Speaking up in a meeting, walking into a room, making a call. Those moments are already "
                "heavily rehearsed, just in the wrong direction: you have imagined them going badly many "
                "times.",
                "A hypnosis session is structured rehearsal in the other direction. In a relaxed, "
                "focused state, you walk through the situation going well — posture, voice, what you say "
                "first — and that version gets some of the vividness the anxious version has been "
                "getting for free.",
            ],
            "works_on": [
                "A specific upcoming situation, if you name it — a presentation, a date, an interview, a difficult conversation.",
                "The physical signature of confidence: breathing, posture, unhurried speech.",
                "Recalling times you already handled something well, so the evidence is yours rather than borrowed.",
                "An anchor to use in the moment itself, when there is no time for a full session.",
            ],
            "expect": "Sessions run 15 to 30 minutes and end with a clear return to full alertness, so "
                      "they work well the morning of, or the evening before. Save the session and replay "
                      "it as the date gets closer.",
            "faq": [
                ("Is this just positive affirmations?",
                 "No. Affirmations assert something; a hypnosis session builds a scene and lets you "
                 "rehearse it in a relaxed state, which most people find lands more easily than "
                 "repeating a claim they do not yet believe."),
                ("How specific should my description be?",
                 "As specific as you like. \"Nervous about Thursday's presentation to twelve people\" "
                 "produces a more useful session than \"more confidence\"."),
                ("Is what I type stored anywhere?",
                 "Only on your phone, and only if you save the session. With Onira Cloud, it is sent "
                 "to write the session and not stored; on the device, nothing is sent."),
            ],
        },
        "stress": {
            "slug": "stress",
            "nav": "Stress",
            "card": "Come down from a demanding day and recover properly.",
            "title": "Self-Hypnosis for Stress Relief — Written for You | Onira",
            "desc": "Guided self-hypnosis for stress, written on your phone around the pressure you "
                    "are actually under, and narrated aloud. Private, can run offline.",
            "h1": "Self-hypnosis for stress relief",
            "lede": "A session for the end of a demanding day — deliberate physical release first, then "
                    "some distance from what is causing the pressure.",
            "why_title": "Why hypnosis helps with stress",
            "why": [
                "Sustained stress keeps the body ready for action long after the demand has passed. "
                "You notice it as a tight jaw, shallow breathing, a short fuse, difficulty settling — "
                "recovery that never quite happens because nothing signals that the day is over.",
                "A guided session is that signal. Slow narration and staged physical release move you "
                "out of the braced state, and the imagery that follows gives you a vantage point on the "
                "pressure rather than being inside it.",
            ],
            "works_on": [
                "Staged release of held tension — hands, jaw, shoulders, breathing.",
                "Separating what is genuinely urgent from what merely feels urgent right now.",
                "A recovery point in the day, so pressure does not simply accumulate.",
                "A specific source of stress, if you name it — workload, a move, caring for someone, money.",
            ],
            "expect": "Sessions run 15 to 30 minutes and end by bringing you back alert, so they fit "
                      "into a lunch break or the gap between work and the evening as easily as bedtime.",
            "faq": [
                ("How often should I use it?",
                 "As often as it helps. Many people use a short session daily for a stretch, then keep "
                 "one saved for demanding days."),
                ("What is the difference from the anxiety theme?",
                 "Stress sessions focus on recovering from real ongoing pressure; anxiety sessions focus "
                 "on the anticipation loop and the fear itself. Use whichever describes your week."),
                ("Can I listen with headphones on the train?",
                 "You can, but treat it as relaxation rather than a full session — do not use it while "
                 "driving or doing anything that needs your attention."),
            ],
        },
        "smoking": {
            "slug": "quit-smoking",
            "nav": "Quitting smoking",
            "card": "Support a decision you have already made, craving by craving.",
            "title": "Self-Hypnosis to Quit Smoking — Written for You | Onira",
            "desc": "Guided self-hypnosis to support quitting smoking, written on your phone around "
                    "your own triggers and reasons, and narrated aloud. Private and free.",
            "h1": "Self-hypnosis to quit smoking",
            "lede": "A session that works on the moment of the craving — the trigger, the ritual, the "
                    "reason you are quitting — rather than on willpower.",
            "why_title": "Why hypnosis is used for quitting smoking",
            "why": [
                "Smoking is held in place by more than nicotine: the coffee, the walk outside, the "
                "phone call, the moment after a meal. Each of those is a learned cue, and cues respond "
                "to rehearsal — which is what a hypnosis session provides.",
                "Sessions work on two fronts. They rehearse the cue arriving and passing without the "
                "cigarette, and they keep your own reason for quitting vivid, so the decision does not "
                "have to be remade under pressure every time.",
            ],
            "works_on": [
                "Your specific triggers, if you name them — the morning coffee, the drive, stress at work.",
                "Riding out a craving as a wave that peaks and passes, instead of a demand to be met.",
                "Your reason for quitting, in your own terms — health, money, children, breath, control.",
                "The identity shift from \"trying to quit\" to someone who does not smoke.",
            ],
            "expect": "Sessions run 15 to 30 minutes and end fully alert. Many people listen daily "
                      "through the first weeks — the period when cues fire hardest — and keep a saved "
                      "session for difficult days afterwards.",
            "faq": [
                ("Will one session make me stop smoking?",
                 "No. Onira supports a decision you have already made; it is not a cure and makes no "
                 "clinical claim. Nicotine replacement, prescribed medication and cessation services "
                 "are worth discussing with a doctor or pharmacist."),
                ("When should I listen?",
                 "Ideally before the times of day your cravings are strongest, and again whenever a "
                 "difficult day is coming."),
                ("Does it work for vaping too?",
                 "The same structure applies — type in what you actually want to stop and the session "
                 "is written around that."),
            ],
        },
        "focus": {
            "slug": "focus",
            "nav": "Focus",
            "card": "Settle a scattered mind before work that needs your attention.",
            "title": "Self-Hypnosis for Focus and Concentration | Onira",
            "desc": "Guided self-hypnosis for focus, written on your phone around the work you are "
                    "about to do, and narrated aloud. It can run fully offline.",
            "h1": "Self-hypnosis for focus",
            "lede": "A shorter, brighter session to clear the noise before study, writing, or work that "
                    "needs sustained attention.",
            "why_title": "Why hypnosis helps with focus",
            "why": [
                "Losing focus is usually not a shortage of attention but a surplus of competing claims "
                "on it — notifications, half-finished tasks, the low hum of everything else you should "
                "be doing. Attention is already trained on something; it is just not the thing in front "
                "of you.",
                "Hypnosis is, at its simplest, sustained focused attention. A session narrows the field "
                "deliberately, sets aside what is not for now, and rehearses starting — which is "
                "usually the hardest part of a long stretch of work.",
            ],
            "works_on": [
                "Narrowing attention to one task and setting the rest down for a defined period.",
                "The friction of starting, rehearsed until the first minute is unremarkable.",
                "Returning to the task after an interruption without losing the thread.",
                "A specific piece of work, if you name it — an exam, a chapter, a build, a deadline.",
            ],
            "expect": "Use a focus session immediately before the work itself. It ends clearly alert "
                      "and forward-leaning rather than sleepy, so you can move straight into the task.",
            "faq": [
                ("Should I listen while working?",
                 "No — listen first, then work. The session asks for your attention; the task needs it "
                 "afterwards."),
                ("Is this useful for studying?",
                 "That is one of the most common uses. Naming the subject and the exam date makes the "
                 "session noticeably more specific."),
                ("Can I make it shorter?",
                 "Sessions target roughly 15 to 30 minutes. You can stop at any point — nothing breaks "
                 "if you end early."),
            ],
        },
        "weight": {
            "slug": "weight-loss",
            "nav": "Weight",
            "card": "Work on habits and the relationship with food, not on rules.",
            "title": "Self-Hypnosis for Weight Loss and Eating Habits | Onira",
            "desc": "Self-hypnotherapy for weight loss and eating habits, written on your phone around "
                    "your own patterns and narrated aloud. Private, free, no subscription.",
            "h1": "Self-hypnosis for weight and eating habits",
            "lede": "A session about the moments around eating — the evening, the boredom, the reward — "
                    "rather than about what you are allowed to eat.",
            "why_title": "Why hypnosis is used for eating habits",
            "why": [
                "Most eating that people want to change is not driven by hunger. It is a habit attached "
                "to a moment: the hour after dinner, the drive home, the end of a hard day, something to "
                "do with your hands. Rules do not touch that, because the moment arrives before any "
                "decision does.",
                "A hypnosis session rehearses those moments differently — noticing the cue, letting it "
                "pass, and building a calmer relationship with eating in general. The emphasis is on "
                "how you eat and why, not on restriction.",
            ],
            "works_on": [
                "The specific moment your habit fires, if you name it — evenings, stress, boredom, celebration.",
                "Eating slowly and noticing fullness rather than finishing automatically.",
                "Separating appetite from comfort-seeking, without treating either as a failure.",
                "A steadier internal tone, since self-criticism tends to feed the cycle rather than break it.",
            ],
            "expect": "Sessions run 15 to 30 minutes and end fully alert. Listening at a consistent time "
                      "— many people choose late afternoon, before the hardest hours — tends to work "
                      "better than listening only after a difficult day.",
            "faq": [
                ("Is this a diet?",
                 "No. Onira gives no dietary, nutritional or medical advice and sets no rules about "
                 "food. It works on habits and the relationship with eating."),
                ("Will it make me lose weight?",
                 "It makes no such claim. Weight is a medical topic; a doctor or dietitian is the right "
                 "place for a plan."),
                ("What if I have a history of disordered eating?",
                 "Please speak to a clinician rather than using a self-help tool. Onira is not designed "
                 "for eating disorders and will redirect content that heads that way."),
                ("How can I hypnotize myself to eat less?",
                 "You do not suppress appetite; you rehearse the moments around eating — the evening snack, the boredom, the reward — so the automatic reach loosens. A session written around your own pattern, repeated for a few weeks, is the realistic version. It is a relaxation tool, not a diet or a treatment."),
            ],
        },
        "fear": {
            "slug": "fear-and-phobias",
            "nav": "Fear",
            "card": "Face the flight, the drive or the height with a rehearsed calm.",
            "title": "Self-Hypnosis for Fear and Phobias | Onira",
            "desc": "Guided self-hypnosis for fear of flying, driving or heights, written on your "
                    "phone around the situation you actually face. Private, free, can run offline.",
            "h1": "Self-hypnosis for fear and phobias",
            "lede": "A session built around one specific situation — the flight, the lift, the "
                    "motorway — rehearsed slowly enough that your body stops treating it as an "
                    "emergency.",
            "why_title": "Why hypnosis helps with a specific fear",
            "why": [
                "A fear is rarely argued away. The reaction arrives before the reasoning does: the "
                "chest tightens, the attention narrows, and the situation is over before any "
                "sensible thought gets a turn. Guided hypnosis works on the part that moves first "
                "— slow, paced language settles the body, and a settled body reacts differently to "
                "the same trigger.",
                "From there the session rehearses the scene rather than avoiding it. You walk "
                "through the boarding gate, the roundabout, the glass lift, at a pace you can stay "
                "calm through. Repeated rehearsal is what makes the real thing feel familiar "
                "instead of sudden.",
            ],
            "works_on": [
                "The physical spike — breath, chest, hands — slowed deliberately before the scene begins.",
                "Avoidance itself: the situation gets smaller every time it is faced calmly in rehearsal.",
                "An anchor to use in the moment: a breath, a word, a gesture that recalls the session.",
                "Your own situation, if you type it in — a flight next month, a driving test, a tunnel.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes. You stay aware throughout, and the "
                      "session always closes by bringing you back to full alertness — so it can be "
                      "used the morning of the flight, not only the night before. Most people "
                      "listen with headphones somewhere they will not be interrupted.",
            "faq": [
                ("Can self-hypnosis cure a phobia?",
                 "No. Guided relaxation and mental rehearsal are a self-help tool, and many people "
                 "find them useful for an everyday fear. A phobia that limits your life is treated "
                 "by a clinician — often very effectively — and that is the conversation to have."),
                ("Should I listen during the flight itself?",
                 "You can, and many people do. The session ends by returning you to full alertness, "
                 "so it is safe before or during — but never while driving, even a session about "
                 "driving."),
                ("Do I have to describe what scares me?",
                 "No, the theme alone works. If you do describe it, the detail makes the rehearsal "
                 "sharper — and it can stay on your phone, because the model can run locally."),
            ],
        },
        "learning": {
            "slug": "memory-and-learning",
            "nav": "Memory",
            "card": "Settle into the state where studying actually sticks.",
            "title": "Self-Hypnosis for Memory and Learning | Onira",
            "desc": "Guided self-hypnosis for studying, recall and language learning, written on "
                    "your phone around what you are learning. Free, private, can run offline.",
            "h1": "Self-hypnosis for memory and learning",
            "lede": "A session for the state learning needs — unhurried, undistracted attention — "
                    "written around the exam, the language or the material in front of you.",
            "why_title": "Why hypnosis helps with studying",
            "why": [
                "Most study problems are not memory problems. They are state problems: half your "
                "attention is on the deadline, the phone, or how badly it is going. What gets "
                "encoded in that state is thin, which is why an hour of anxious revision can leave "
                "almost nothing behind.",
                "A guided session lowers the noise first, then puts the material into the quiet it "
                "leaves. Recall is rehearsed the way it will actually be needed — the word arriving "
                "in conversation, the answer arriving in the exam room — so the practice matches "
                "the moment.",
            ],
            "works_on": [
                "The restlessness that makes a study session collapse into ten minutes of scrolling.",
                "Exam-day recall: rehearsing retrieval under calm conditions rather than only rereading.",
                "Language learning — hearing yourself speak it without the self-consciousness.",
                "A specific subject, if you type one in: an exam date, a vocabulary set, a viva.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes and close by bringing you back to "
                      "full alertness — they are meant to be used before studying, not instead of "
                      "it. A session recorded once can be replayed before every revision block.",
            "faq": [
                ("Will this let me learn while I sleep?",
                 "No. Sleep-learning is not something hypnosis delivers, and Onira does not claim "
                 "it. What a session can do is get you into a state where deliberate study works "
                 "better — the studying still has to happen."),
                ("Can it help me remember something I have forgotten?",
                 "It can help with ordinary recall — a name, a list, where something was left. "
                 "Hypnosis is not a reliable way to recover distant or distressing memories, and "
                 "Onira is not written for that."),
                ("Is it useful for language learning specifically?",
                 "Yes — mainly for the confidence half. Sessions rehearse speaking without "
                 "hesitation, which is usually what blocks a language you already partly know."),
            ],
        },
        "motivation": {
            "slug": "motivation-and-energy",
            "nav": "Motivation",
            "card": "Start the thing you have been circling for a week.",
            "title": "Self-Hypnosis for Motivation and Energy | Onira",
            "desc": "Guided self-hypnosis for procrastination, low energy and getting started, "
                    "written on your phone around the task you are avoiding. Free and private.",
            "h1": "Self-hypnosis for motivation and energy",
            "lede": "A session about starting — the ten minutes before the task, where motivation "
                    "is actually won or lost — written around the thing you keep putting off.",
            "why_title": "Why hypnosis helps with procrastination",
            "why": [
                "Procrastination is rarely laziness. It is usually avoidance of a feeling attached "
                "to the task — it will be boring, it will expose that you are behind, it will not "
                "be good enough. The task gets postponed because the feeling does, and the feeling "
                "grows every hour it waits.",
                "A session addresses the feeling rather than lecturing you about the task. In a "
                "settled state, starting is rehearsed in detail: sitting down, opening the file, "
                "the first small action. Having rehearsed the start, the start is what stops "
                "being the hard part.",
            ],
            "works_on": [
                "The stall before beginning — rehearsed as a sequence you have already been through.",
                "Flat, heavy energy in the afternoon, addressed as tension rather than as a lack of will.",
                "The all-or-nothing story that a task must be done perfectly or not begun at all.",
                "One specific task, if you type it in: the tax return, the gym, the message you owe.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes and end by bringing you back to full "
                      "alertness, deliberately — this is a theme to use before the task, not at "
                      "bedtime. Many people record one and replay it as a start-of-day ritual.",
            "faq": [
                ("Will one session make me productive?",
                 "No, and any tool promising that is overselling. What a session reliably does is "
                 "lower the resistance to starting once; doing that repeatedly is what changes a "
                 "habit."),
                ("Is low energy something hypnosis can fix?",
                 "Relaxation can help with energy that is really tension or poor sleep. Persistent "
                 "exhaustion is a medical question first — worth raising with a doctor rather than "
                 "an app."),
                ("Can I use it for exercise motivation?",
                 "Yes. Rehearsing the start — putting the shoes on, leaving the flat — works better "
                 "than rehearsing the workout itself, and that is how the session is written."),
            ],
        },
        "habits": {
            "slug": "nervous-habits",
            "nav": "Nervous habits",
            "card": "Interrupt nail biting or jaw clenching before it runs.",
            "title": "Self-Hypnosis for Nervous Habits | Onira",
            "desc": "Guided self-hypnosis for nail biting, teeth grinding and jaw clenching, "
                    "written on your phone around your own trigger. Private, free, can run offline.",
            "h1": "Self-hypnosis for nervous habits",
            "lede": "A session for the habits that run without you — biting, clenching, picking — "
                    "aimed at the moment just before they start.",
            "why_title": "Why hypnosis helps with a nervous habit",
            "why": [
                "These habits are not decisions. By the time you notice, the hand is already at "
                "your mouth and the jaw has already been tight for an hour. Willpower arrives too "
                "late to be the tool, which is why deciding to stop so rarely works on its own.",
                "What a session works on is the gap before the habit — the tension that precedes "
                "it and the cue that sets it off. Rehearsing a different response to the same cue, "
                "in a relaxed state, is how the automatic part gets something else to do.",
            ],
            "works_on": [
                "The build-up: shoulders, jaw and hands released before the habit has a reason to start.",
                "Cue awareness — noticing the moment of reaching, which is the only moment you can act in.",
                "A replacement action rehearsed until it is as automatic as the one it replaces.",
                "Your own trigger, if you type it in: meetings, driving, screens, a particular time of day.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes and close by returning you to full "
                      "alertness. Habits respond to repetition rather than intensity, so a "
                      "recorded session replayed daily does more than an occasional long one.",
            "faq": [
                ("Does this work for teeth grinding at night?",
                 "It can help with the daytime clenching that feeds it. Night grinding is a dental "
                 "matter — worn enamel and jaw pain need a dentist, and a guard often does more "
                 "than any relaxation session."),
                ("How long before a habit changes?",
                 "Longer than one session. These are automatic patterns built over years, and the "
                 "realistic expectation is gradual reduction with daily use, not a switch."),
                ("Is skin picking or hair pulling the same thing?",
                 "They can be more than a nervous habit, and when they cause real distress or "
                 "damage they are worth taking to a clinician. Onira is a relaxation tool, not a "
                 "treatment for them."),
            ],
        },
        "pain": {
            "slug": "pain",
            "nav": "Pain",
            "card": "Ease the bracing and the dread that make pain louder.",
            "title": "Self-Hypnosis for Pain — Written for You | Onira",
            "desc": "Guided self-hypnosis alongside your treatment: less bracing, less dread of the "
                    "next flare, easier nights. A comfort tool, not a cure. Can run offline.",
            "h1": "Self-hypnosis for living with pain",
            "lede": "A session for the parts of pain that are not the injury itself — the bracing, the "
                    "dread of the next flare, and the nights it takes from you.",
            "why_title": "What hypnosis can and cannot do about pain",
            "why": [
                "Pain is never only a signal from the body. How much of your attention it holds, how "
                "tightly you brace around it, how much you dread the next episode — all of that changes "
                "how loud it gets. Those are the parts a guided session can reach, and they are often "
                "the difference between a difficult day and an impossible one.",
                "What it does not do is remove the cause. This theme is written as a companion to your "
                "treatment, never a replacement for it, and it is not a reason to skip an appointment "
                "or change what you have been prescribed. Pain that is new, worsening or unexplained "
                "belongs with a doctor first.",
            ],
            "works_on": [
                "The guarding and muscle tension that build up around a painful area.",
                "Falling asleep when pain keeps pulling your attention back.",
                "The anticipation of the next flare, which tightens everything before it arrives.",
                "Where pain sits in the day — at the edge of your attention rather than the centre of it.",
            ],
            "expect": "Sessions run 15 to 30 minutes and end by bringing you back alert. What people "
                      "describe is usually partial and temporary — turning the volume down rather than "
                      "off — and it tends to come with repetition rather than from one session.",
            "faq": [
                ("Can hypnosis cure my pain?",
                 "No, and anything that tells you otherwise is selling something. Relaxation and "
                 "suggestion are widely used alongside medical care to make pain easier to live with. "
                 "Onira is a relaxation tool in that sense — a complement, not a treatment."),
                ("Will I still feel the pain?",
                 "Most likely yes. The realistic aim is that it takes up less of you: less tension "
                 "around it, less dread before it, more room for the rest of the day."),
                ("Is it safe with my medication?",
                 "A session does not interact with anything you take. What matters is that you never "
                 "reduce or stop a prescribed treatment because a session helped — that decision "
                 "belongs to whoever prescribed it."),
                ("What about migraine?",
                 "The tension and anticipation around an attack are reachable; the attack itself is a "
                 "neurological event and a medical matter. Do not use a session as a substitute for "
                 "treatment that works for you."),
            ],
        },
        "ibs": {
            "slug": "ibs",
            "nav": "IBS",
            "card": "Calm the gut-brain loop that keeps flare-ups going.",
            "title": "Self-Hypnosis for IBS — Written for You | Onira",
            "desc": "Guided self-hypnosis for the stress side of IBS: calmer gut, less anticipation, "
                    "easier days. A relaxation tool alongside your care, not a treatment.",
            "h1": "Self-hypnosis for IBS",
            "lede": "A session for the loop where stress worsens symptoms and symptoms feed stress — the "
                    "part of IBS that responds to calm.",
            "why_title": "Why relaxation reaches the gut",
            "why": [
                "The gut and the nervous system are in constant conversation, which is why a stressful "
                "week shows up in your digestion and why the fear of a flare-up in the wrong place can "
                "bring one on. Guided relaxation works on that axis directly: it lowers the alert state "
                "that keeps the loop running.",
                "Worth being precise, because the distinction matters: gut-directed hypnotherapy is an "
                "established option in IBS care, recommended in clinical guidance when other approaches "
                "have not worked — but it is a structured course delivered by a trained therapist. "
                "Onira is not that course. It is a relaxation tool that works on the same stress axis, "
                "and it sits alongside your care rather than replacing it.",
            ],
            "works_on": [
                "The anticipation — planning a day around where the toilets are, and what that costs you.",
                "Abdominal tension and shallow, held breathing during a flare.",
                "Sleep, which suffers in both directions when symptoms are active.",
                "A specific situation, if you name it: a long journey, a restaurant, a day at the office.",
            ],
            "expect": "Sessions run 15 to 30 minutes. Digestive symptoms respond slowly, so judge this "
                      "over weeks of regular use rather than by how one session went.",
            "faq": [
                ("Is this the same as gut-directed hypnotherapy?",
                 "No. That is a structured programme with a trained therapist, usually several sessions "
                 "over a couple of months. Onira writes relaxation sessions around what you describe. "
                 "If you want the clinical protocol, ask your doctor for a referral."),
                ("Should I get diagnosed first?",
                 "Yes. Digestive symptoms have many causes and some need investigating — bleeding, "
                 "unexplained weight loss and a change in your normal pattern all need a doctor, not "
                 "an app."),
                ("Can I use it during a flare-up?",
                 "You can, and many people do. Sit or lie somewhere you will not be interrupted, and "
                 "treat it as easing the tension around the episode rather than stopping it."),
            ],
        },
        "emotional_recovery": {
            "slug": "emotional-recovery",
            "nav": "Emotional recovery",
            "card": "Settle after something hard, without reliving it.",
            "title": "Self-Hypnosis for Emotional Recovery | Onira",
            "desc": "Guided self-hypnosis for the aftermath of a hard time: calmer nights, less "
                    "rumination, steadier days. A relaxation tool, not trauma therapy.",
            "h1": "Self-hypnosis for emotional recovery",
            "lede": "A session for the aftermath — when the hard thing has passed but your sleep, your "
                    "nerves and your attention have not caught up yet.",
            "why_title": "Calming the aftermath, not reopening it",
            "why": [
                "After something difficult, the body often stays braced long after the event is over. "
                "It shows up as broken sleep, a short fuse, thoughts that circle back at night, a "
                "startle response that has not settled. Those are ordinary aftershocks, and they "
                "respond well to deliberate calm.",
                "These sessions are written to settle that state, not to go back into what caused it. "
                "They will not ask you to revisit a memory or describe what happened. That kind of "
                "work is real, it helps, and it is done with a trained professional who can stay with "
                "you through it — not alone with a phone.",
            ],
            "works_on": [
                "Sleep that broke after a difficult period and has not come back.",
                "Rumination at night — the same scene replaying without resolution.",
                "A body that stays on alert: tight chest, clenched jaw, jumping at small things.",
                "Getting through ordinary days while something heavy is still settling.",
            ],
            "expect": "Sessions run 15 to 30 minutes and always end by bringing you fully alert. If a "
                      "session ever leaves you more distressed rather than calmer, stop using it and "
                      "talk to someone qualified.",
            "faq": [
                ("Can this treat trauma or PTSD?",
                 "No, and it is not written to try. Flashbacks, nightmares, dissociation or avoidance "
                 "that shapes your life are treatable — by a clinician trained in trauma. Onira is a "
                 "relaxation tool for the aftermath, used alongside that kind of help if you have it."),
                ("Will a session make me remember things?",
                 "It is not designed to, and it will not ask you to go looking. Hypnosis is also not a "
                 "reliable way to recover memories — a well-known finding, and one reason this theme "
                 "stays on calming the present rather than digging into the past."),
                ("What if I start feeling worse during a session?",
                 "End it, open your eyes, and come back to the room. That reaction is a signal to work "
                 "with a person rather than an app, and it is worth taking seriously rather than "
                 "pushing through."),
                ("Is grief the same thing?",
                 "Close enough that the theme suits it. Sessions can steady the days and the nights; "
                 "they will not shorten grief, and they are not meant to."),
            ],
        },
        "anger": {
            "slug": "anger",
            "nav": "Anger",
            "card": "Take the heat out of the moment before you react.",
            "title": "Self-Hypnosis for Anger and Irritability | Onira",
            "desc": "Guided self-hypnosis to ease anger and short tempers: calm the body first, then "
                    "rehearse a slower reaction to your own triggers. Private, free, can run offline.",
            "h1": "Self-hypnosis for anger and a short temper",
            "lede": "A session for the seconds before you snap: the heat, the clenched jaw, the sentence "
                    "you will regret. Written around what sets you off.",
            "why_title": "Why a calm rehearsal helps with anger",
            "why": [
                "Anger rarely starts at the moment you shout. The body is already tense, the jaw tight "
                "and the breathing short, and by the time you notice, the reaction is under way. "
                "Trying to argue yourself out of it at that point is the hardest possible moment to do it.",
                "A guided session works earlier. It lowers the baseline tension first, because a calm "
                "body gives the habit less to feed on, then walks you through your usual trigger with a "
                "slower response. Rehearsed in a relaxed state, that response starts to arrive sooner "
                "than the automatic one.",
            ],
            "works_on": [
                "Lowering the background tension that makes small things feel large.",
                "The first signs in the body, heat, jaw, shoulders, which are the cue you can still act on.",
                "A specific trigger if you type it in: traffic, a colleague, a child, a message.",
                "The pause itself, rehearsed until it comes without effort.",
            ],
            "expect": "Sessions run roughly 15 to 30 minutes and end by returning you to full alertness. "
                      "The calm is noticeable at once; a changed reaction comes with repetition over "
                      "weeks, not from one session.",
            "faq": [
                ("Can self-hypnosis cure anger problems?",
                 "No. It is a relaxation tool that can make the build-up easier to catch. If anger "
                 "leads you to hurt someone or yourself, or feels out of your control, talk to a "
                 "professional: Onira is not a treatment."),
                ("Is it for my partner or my child?",
                 "A session is for the person listening and works only if they choose it. Using it to "
                 "change someone else is not what it is for."),
                ("How long before I notice a difference?",
                 "Most people feel calmer after the first session. A different reaction in the moment "
                 "takes repetition, so plan on a few weeks of regular use."),
            ],
        },
        "burnout": {
            "slug": "burnout",
            "nav": "Burnout",
            "card": "Recover a little ground when work has emptied you out.",
            "title": "Self-Hypnosis for Burnout and Exhaustion | Onira",
            "desc": "Guided self-hypnosis for the tired, wired state of burnout: real rest, switching "
                    "work off, and sleep. A relaxation aid, not a treatment. Can run offline.",
            "h1": "Self-hypnosis for burnout and exhaustion",
            "lede": "A session for when rest no longer feels like rest: the tired-but-wired evenings, "
                    "the work that follows you home, the sleep that does not repair anything.",
            "why_title": "What a session can and cannot do for burnout",
            "why": [
                "Burnout is not fixed by a technique. It comes from load, and the load has to change. "
                "What a guided session can do is give you a reliable stretch each day where nothing is "
                "asked of you, which is harder to get than it sounds when your mind keeps running the "
                "to-do list.",
                "It is written as a companion to the rest of your recovery, never a replacement. "
                "If you cannot function, sleep has collapsed for weeks, or you feel hopeless, that "
                "belongs with a doctor first.",
            ],
            "works_on": [
                "Switching work off at the end of the day instead of carrying it to bed.",
                "Falling asleep when the mind replays the day.",
                "Letting the body drop out of its constant readiness.",
                "A few protected minutes in which nothing needs deciding.",
            ],
            "expect": "Sessions run 15 to 30 minutes, and a short one can be played in a break at work. "
                      "What people describe is feeling more rested for a while, which adds up with daily "
                      "use. It does not replace time off or a conversation about workload.",
            "faq": [
                ("Can hypnosis cure burnout?",
                 "No. It can help you rest and sleep better while you deal with the causes. Onira is a "
                 "relaxation tool, not a treatment."),
                ("When should I see a doctor?",
                 "If exhaustion has lasted weeks, you cannot work or care for yourself, or your mood "
                 "is dropping, see a doctor or a therapist. Do not wait for a session to fix it."),
                ("Can I use it during the workday?",
                 "Yes, in a quiet place. Do not use it while driving or doing anything that needs attention."),
            ],
        },
        "night_waking": {
            "slug": "waking-up-at-night",
            "nav": "Waking at night",
            "card": "Fall back asleep after waking at 3 a.m.",
            "title": "Self-Hypnosis for Waking Up at Night | Onira",
            "desc": "A guided session for waking in the night and not getting back to sleep: lower the "
                    "alertness, let go of the clock, drift off again. Private, can run offline.",
            "h1": "Self-hypnosis for waking up in the night",
            "lede": "A session for the 3 a.m. wake-up: the racing thought, the clock you cannot stop "
                    "checking, the dread of the morning.",
            "why_title": "Why falling back asleep is the hard part",
            "why": [
                "Waking briefly in the night is normal. What keeps you awake is what happens next: "
                "checking the time, counting the hours left, getting a little more alert with each "
                "calculation. The effort to sleep is itself what wakes you.",
                "A session meant for the middle of the night is slow and low on purpose. It gives your "
                "attention somewhere gentle to rest, takes the pressure off sleeping, and does not ask "
                "you to do anything.",
            ],
            "works_on": [
                "Letting go of the clock and the arithmetic of how much sleep is left.",
                "Quieting the thought that started the wake-up.",
                "Relaxing the body without asking it to try.",
                "Drifting back without being brought up to alertness at the end.",
            ],
            "expect": "Keep the volume low and your phone face-down. Sessions are meant to be played "
                      "to the end or until you fall asleep. Several weeks of the same routine usually "
                      "matter more than any one night.",
            "faq": [
                ("Can I fall asleep during a session?",
                 "That is the point. A sleep session is written so that you can drift off, and nothing "
                 "is lost if you do."),
                ("What if I wake up at the same hour every night?",
                 "A regular pattern is worth mentioning to a doctor, especially with loud snoring, "
                 "pain, or daytime exhaustion. A session can ease the waking, not diagnose it."),
                ("Should I look at my phone at 3 a.m.?",
                 "Dim the screen, start the session, and put the phone face-down. Avoid anything else on it."),
            ],
        },
    },
}

# ----------------------------------------------------------------- French ----

FR = {
    "code": "fr",
    "label": "FR",
    "name": "Français",
    "base": "fr",
    "theme_dir": "hypnose",
    "privacy_slug": "confidentialite",
    "ui": {
        "home_name": "Onira",
        "home_crumb": "Accueil",
        "badge_alt": "Disponible sur Google Play",
        "cta_note": "Gratuit, sans compte, sans abonnement. Achat unique pour retirer les publicités.",
        "how_title": "Comment Onira compose votre séance",
        "how_steps": [
            "Vous choisissez un thème et, si vous le souhaitez, vous écrivez une phrase ou deux sur ce qui se passe vraiment.",
            "Un modèle d'IA rédige le script — induction, approfondissement, images, suggestions, ancrage, puis un retour net à l'état de veille. Il peut tourner entièrement sur votre téléphone, hors ligne, ou sur Onira Cloud si vous préférez.",
            "La narration démarre dès que l'ouverture est prête et la suite continue de s'écrire pendant que vous écoutez : une séance complète de 15 à 30 minutes commence en quelques secondes.",
            "Gardez une séance que vous avez aimée et rejouez la même narration quand vous voulez.",
        ],
        "works_title": "Ce que la séance travaille",
        "expect_title": "À quoi s'attendre",
        "faq_title": "Questions fréquentes",
        "privacy_title": "Confidentiel par conception",
        "privacy_body": "Tout peut rester sur votre téléphone, [si le téléphone le permet](/fr/guides/telephones-compatibles-hors-ligne/) : "
                        "Onira exécute son modèle sur l'appareil, hors ligne, et alors le thème choisi, les mots que vous écrivez et "
                        "la séance obtenue ne sont jamais envoyés. Si vous préférez, Onira Cloud écrit "
                        "la séance sur le serveur d'Onira, seulement avec votre accord, et le texte "
                        "n'est pas conservé. Dans les deux cas, aucun compte.",
        "privacy_link": "Lire la politique de confidentialité",
        "safety_title": "Ce n'est pas un traitement médical",
        "safety_body": "Onira est un outil de relaxation et d'auto-hypnose. Ce n'est ni une thérapie, ni "
                       "un avis médical ou psychiatrique, ni un substitut à un suivi professionnel ou aux "
                       "services d'urgence. En cas de détresse ou de danger, contactez une ligne d'écoute "
                       "ou le numéro d'urgence local (en France, le 3114 pour la prévention du suicide).",
        "related_title": "Autres thèmes",
        "foot_tag": "Onira — des séances d'hypnose écrites pour vous, même entièrement hors ligne.",
        "foot_privacy": "Confidentialité",
        "foot_play": "Google Play",
        "head_cta": "Obtenir l'app",
        "langs_label": "Langue",
        "features": ["Écrit une séance d'auto-hypnose personnelle à partir de ce que vous saisissez", "Narrée à voix haute, 15 à 30 minutes", "Peut fonctionner entièrement hors ligne, sur l'appareil", "Thèmes sommeil, anxiété, stress, confiance en soi et plus", "Gratuit, sans compte"],
        "screens_title": "Dans l'application",
        "screens": [
            ("home", "L'accueil d'Onira le soir : un ciel de nuit, une séance de sommeil proposée, les thèmes en tuiles colorées",
             "Le soir, l'app passe à la nuit et vous propose une séance de sommeil."),
            ("day", "L'accueil d'Onira le matin, aux couleurs de l'aube",
             "Les couleurs suivent votre journée : l'aube, le ciel clair, la nuit."),
            ("custom", "L'écran Ma séance avec une phrase saisie",
             "Dites avec vos mots ce qui se passe."),
            ("session", "Une séance en cours, avec l'indicateur de phase",
             "La séance se narre seule, de l'induction jusqu'au retour."),
            ("privacy", "Rien ne quitte le téléphone sans votre accord",
             "Aucun compte. Sur l'appareil, tout fonctionne hors ligne ; Onira Cloud seulement si vous acceptez."),
        ],
    },
    "home": {
        "news_title": "Nouveautés d'Onira 0.18",
        "news": [
            "Onira parle maintenant portugais du Brésil et allemand, avec sa propre voix d'hypnose dans chaque langue : douce et lente, elle change de ton à mesure que la séance s'approfondit.",
            "Au premier lancement, l'app démarre dans la langue du téléphone.",
        ],
        "title": "Onira — Séances d'auto-hypnose écrites pour vous",
        "desc": "Onira écrit une séance d'hypnose personnelle sur votre téléphone et la narre à voix "
                "haute : sommeil, anxiété, stress, confiance. Peut fonctionner hors ligne.",
        "h1": "Des séances d'auto-hypnose écrites pour vous, sur votre téléphone",
        "lede": "La plupart des applications d'hypnose vous donnent le même enregistrement qu'à tout le "
                "monde. Onira écrit une séance pour votre situation, sur le moment, avec un modèle d'IA "
                "qui peut tourner entièrement sur votre appareil — puis vous la narre pendant que vous fermez "
                "les yeux.",
        "intro": [
            "L'hypnose guidée fonctionne mieux quand les mots correspondent à ce que vous portez "
            "réellement. Un enregistrement destiné à tout le monde doit rester vague ; une séance écrite "
            "à partir de la phrase que vous venez de taper peut nommer ce qui vous empêche de dormir et "
            "construire les images autour.",
            "C'est toute l'idée d'Onira. Vous choisissez un thème, ajoutez autant de détails que vous "
            "voulez, et un petit modèle de langage à poids ouverts, sur votre téléphone, rédige un "
            "script complet suivant l'arc classique d'une séance d'hypnothérapie.",
        ],
        "themes_title": "Choisissez un thème",
    },
    "themes": {
        "anxiety": {
            "slug": "anxiete",
            "nav": "Anxiété",
            "card": "Desserrer l'étau des pensées anxieuses et apaiser le corps.",
            "title": "Auto-hypnose pour l'anxiété — écrite pour vous | Onira",
            "desc": "Auto-hypnose guidée contre l'anxiété, écrite sur votre téléphone à partir de ce qui "
                    "vous inquiète vraiment, et narrée à voix haute. Privée et gratuite.",
            "h1": "Auto-hypnose pour l'anxiété",
            "lede": "Une séance guidée qui ralentit d'abord le corps, puis travaille la pensée anxieuse "
                    "elle-même — écrite autour de ce qui vous inquiète réellement.",
            "why_title": "Pourquoi l'hypnose aide face à l'anxiété",
            "why": [
                "L'anxiété occupe deux systèmes à la fois : un corps en alerte et un esprit qui répète "
                "le scénario. L'hypnose guidée s'adresse directement au premier — un rythme lent, une "
                "voix posée, une respiration régulière font redescendre l'état d'alerte — et c'est "
                "précisément ce qui rend le second plus facile à relâcher.",
                "Dans cet état apaisé, la suggestion agit autrement. Plutôt que de discuter avec une "
                "pensée anxieuse, la séance propose une version plus calme de la même scène et vous la "
                "fait répéter, pour qu'elle revienne avec moins de charge.",
            ],
            "works_on": [
                "Les tensions physiques — mâchoire, épaules, poitrine, ventre — relâchées étape par étape.",
                "La boucle d'anticipation du pire, remplacée par une réaction calme déjà répétée.",
                "Un ancrage réutilisable ensuite : une respiration, un mot, un geste qui rappelle l'état de la séance.",
                "Une inquiétude précise, si vous l'écrivez : un entretien, un vol, une conversation redoutée.",
            ],
            "expect": "Les séances durent environ 15 à 30 minutes. Vous restez conscient du début à la "
                      "fin — l'hypnose est une attention focalisée, pas un sommeil ni une perte de "
                      "contrôle — et la séance se termine toujours par un retour net à l'état de veille. "
                      "Un casque, assis ou allongé, dans un endroit sans interruption.",
            "faq": [
                ("L'auto-hypnose fonctionne-t-elle vraiment contre l'anxiété ?",
                 "La relaxation guidée et la suggestion sont couramment utilisées comme outil d'aide "
                 "personnelle face à l'anxiété et au stress du quotidien, et beaucoup de personnes les "
                 "trouvent apaisantes. Onira est un outil de relaxation, pas un traitement d'un trouble "
                 "anxieux : cela se discute avec un professionnel de santé."),
                ("Puis-je l'écouter au coucher ?",
                 "Oui, mais la séance se termine par un retour à la vigilance. Si votre objectif est de "
                 "vous endormir, le thème sommeil est écrit pour cela."),
                ("Dois-je écrire quelque chose de personnel ?",
                 "Non, le thème suffit. Et si vous écrivez quelque chose, cela peut rester sur votre "
                 "téléphone : avec le modèle local, rien n'est envoyé. Avec Onira Cloud, seulement "
                 "si vous acceptez, c'est envoyé pour écrire la séance, puis non conservé."),
            ],
        },
        "sleep": {
            "slug": "sommeil",
            "nav": "Sommeil",
            "card": "Calmer un esprit trop actif et laisser le sommeil venir.",
            "title": "Auto-hypnose pour le sommeil — écrite pour vous | Onira",
            "desc": "Hypnose guidée pour dormir, écrite sur votre téléphone à partir de ce qui vous tient "
                    "éveillé, et narrée à voix haute. Peut fonctionner entièrement hors ligne.",
            "h1": "Auto-hypnose pour le sommeil",
            "lede": "Une séance lente et peu stimulante, pour le moment où vous êtes au lit et où votre "
                    "esprit refuse de s'arrêter.",
            "why_title": "Pourquoi l'hypnose aide à s'endormir",
            "why": [
                "La difficulté à s'endormir tient rarement à un manque de fatigue. C'est le plus souvent "
                "un esprit encore en marche : la journée qui repasse, le lendemain qui se prépare, la "
                "vérification permanente de savoir si le sommeil arrive. Une séance guidée donne à cette "
                "attention un endroit doux où se poser — exactement ce dont le sommeil a besoin.",
                "Le rythme fait l'essentiel du travail : les phrases ralentissent, les images se "
                "simplifient, il n'y a rien à décider ni à suivre de près. Beaucoup de personnes cessent "
                "d'écouter consciemment bien avant la fin — c'est le résultat recherché.",
            ],
            "works_on": [
                "Un relâchement progressif du corps, des pieds vers le haut, pour déposer la journée.",
                "L'habitude de surveiller si l'on dort enfin, remplacée par quelque chose de facile à suivre.",
                "Des images répétitives et ralentissantes : un escalier qui descend, l'eau, un long couloir calme.",
                "Une raison précise de ne pas dormir, si vous l'écrivez : une échéance, une discussion, un réveil à 3 h.",
            ],
            "expect": "Réglez le volume bas et laissez la séance se dérouler. Elle dure 15 à 30 minutes ; "
                      "inutile de tenir jusqu'au bout, et rien à faire si vous vous endormez. Si une "
                      "séance vous convient, enregistrez-la et rejouez la même chaque soir.",
            "faq": [
                ("Est-ce que la fin va me réveiller ?",
                 "Les séances de sommeil sont écrites pour s'estomper, pas pour vous ramener à la "
                 "vigilance. Pour un réveil net, utilisez plutôt un thème de journée. Pour une sieste, la "
                 "[micro-sieste](/fr/hypnose/micro-sieste/) vous réveille au bout d'une vingtaine de minutes."),
                ("Puis-je l'utiliser tous les soirs ?",
                 "Oui. Les séances enregistrées se rejouent à l'identique, et l'habitude aide : la même "
                 "narration devient un signal d'endormissement."),
                ("Faut-il une connexion internet ?",
                 "Pas si les séances sont écrites sur votre téléphone : le modèle se télécharge une "
                 "fois, ensuite tout est généré et narré hors ligne. Onira Cloud, l'autre option, "
                 "demande une connexion."),
            ],
        },
        "confidence": {
            "slug": "confiance-en-soi",
            "nav": "Confiance en soi",
            "card": "Répéter la version de vous-même que vous savez déjà être.",
            "title": "Auto-hypnose pour la confiance en soi | Onira",
            "desc": "Auto-hypnose guidée pour la confiance en soi, écrite sur votre téléphone à partir de "
                    "la situation que vous affrontez, et narrée à voix haute. Gratuite.",
            "h1": "Auto-hypnose pour la confiance en soi",
            "lede": "Une séance fondée sur la répétition mentale : vous voir gérer la situation, avec "
                    "assez de détails pour que cela cesse d'être hypothétique.",
            "why_title": "Pourquoi l'hypnose aide la confiance en soi",
            "why": [
                "La confiance manque rarement en général : elle manque dans des situations précises. "
                "Prendre la parole en réunion, entrer dans une pièce, passer un appel. Ces moments sont "
                "déjà énormément répétés, mais dans le mauvais sens — vous les avez imaginés mal se "
                "passer un grand nombre de fois.",
                "Une séance d'hypnose est une répétition structurée dans l'autre sens. Dans un état "
                "détendu et focalisé, vous traversez la situation qui se passe bien — la posture, la "
                "voix, la première phrase — et cette version gagne un peu de la netteté que la version "
                "anxieuse obtenait gratuitement.",
            ],
            "works_on": [
                "Une situation précise à venir, si vous la nommez : une présentation, un rendez-vous, un entretien, une conversation difficile.",
                "La signature physique de l'assurance : la respiration, la posture, un débit sans précipitation.",
                "Le rappel de fois où vous avez déjà bien géré, pour que la preuve vienne de vous.",
                "Un ancrage utilisable dans l'instant, quand il n'y a pas le temps d'une séance entière.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent par un retour net à la "
                      "vigilance : elles s'écoutent aussi bien le matin même que la veille au soir. "
                      "Enregistrez la séance et rejouez-la à l'approche de l'échéance.",
            "faq": [
                ("Est-ce que ce sont juste des affirmations positives ?",
                 "Non. Une affirmation énonce ; une séance d'hypnose construit une scène et vous la fait "
                 "répéter dans un état détendu, ce que la plupart des gens trouvent plus efficace que de "
                 "répéter une phrase à laquelle ils ne croient pas encore."),
                ("Jusqu'où détailler ma description ?",
                 "Autant que vous voulez. « Stressé par la présentation de jeudi devant douze "
                 "personnes » donne une séance bien plus utile que « plus de confiance »."),
                ("Ce que j'écris est-il stocké quelque part ?",
                 "Uniquement sur votre téléphone, et seulement si vous enregistrez la séance. Avec Onira "
                 "Cloud, c'est envoyé pour écrire la séance et non conservé ; sur l'appareil, rien "
                 "n'est envoyé."),
            ],
        },
        "stress": {
            "slug": "stress",
            "nav": "Stress",
            "card": "Redescendre après une journée exigeante et récupérer vraiment.",
            "title": "Auto-hypnose contre le stress — écrite pour vous | Onira",
            "desc": "Auto-hypnose guidée contre le stress, écrite sur votre téléphone à partir de la "
                    "pression que vous vivez, narrée à voix haute. Confidentielle, même hors ligne.",
            "h1": "Auto-hypnose contre le stress",
            "lede": "Une séance pour la fin d'une journée exigeante : d'abord un relâchement physique "
                    "délibéré, puis de la distance avec ce qui met la pression.",
            "why_title": "Pourquoi l'hypnose aide face au stress",
            "why": [
                "Un stress prolongé laisse le corps prêt à agir longtemps après que la demande soit "
                "passée. Cela se traduit par une mâchoire serrée, une respiration courte, de "
                "l'irritabilité, du mal à se poser — une récupération qui n'arrive jamais vraiment, "
                "faute de signal indiquant que la journée est finie.",
                "La séance guidée est ce signal. Une narration lente et un relâchement physique par "
                "étapes font sortir de l'état d'alerte, et les images qui suivent donnent un point de "
                "vue sur la pression au lieu de la subir de l'intérieur.",
            ],
            "works_on": [
                "Le relâchement par étapes des tensions retenues : mains, mâchoire, épaules, respiration.",
                "La séparation entre ce qui est réellement urgent et ce qui en a seulement l'air.",
                "Un point de récupération dans la journée, pour que la pression ne s'accumule pas.",
                "Une source de stress précise, si vous la nommez : charge de travail, déménagement, proche à accompagner, argent.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent en état de veille : elles "
                      "s'insèrent aussi bien dans une pause déjeuner ou entre le travail et la soirée "
                      "qu'au coucher.",
            "faq": [
                ("À quelle fréquence l'utiliser ?",
                 "Aussi souvent que cela aide. Beaucoup écoutent une séance par jour pendant une "
                 "période, puis en gardent une enregistrée pour les journées chargées."),
                ("Quelle différence avec le thème anxiété ?",
                 "Les séances stress visent la récupération après une pression réelle et continue ; les "
                 "séances anxiété visent la boucle d'anticipation et la peur elle-même. Choisissez "
                 "celle qui décrit votre semaine."),
                ("Puis-je écouter au casque dans le train ?",
                 "Oui, mais considérez-le comme de la relaxation plutôt qu'une vraie séance — jamais en "
                 "conduisant ni pendant une activité qui demande votre attention."),
            ],
        },
        "smoking": {
            "slug": "arret-du-tabac",
            "nav": "Arrêt du tabac",
            "card": "Soutenir une décision déjà prise, envie après envie.",
            "title": "Auto-hypnose pour arrêter de fumer | Onira",
            "desc": "Auto-hypnose guidée pour accompagner l'arrêt du tabac, écrite sur votre téléphone à "
                    "partir de vos déclencheurs et de vos raisons, et narrée à voix haute.",
            "h1": "Auto-hypnose pour arrêter de fumer",
            "lede": "Une séance qui travaille le moment de l'envie — le déclencheur, le rituel, votre "
                    "raison d'arrêter — plutôt que la volonté.",
            "why_title": "Pourquoi l'hypnose est utilisée pour arrêter de fumer",
            "why": [
                "Le tabac ne tient pas seulement à la nicotine : il tient au café, à la pause dehors, au "
                "coup de téléphone, au moment après le repas. Chacun de ces instants est un signal "
                "appris, et les signaux appris réagissent à la répétition — c'est exactement ce "
                "qu'offre une séance d'hypnose.",
                "La séance travaille sur deux fronts : elle répète le déclencheur qui arrive et repart "
                "sans cigarette, et elle maintient vivante votre propre raison d'arrêter, pour que la "
                "décision n'ait pas à être reprise sous pression à chaque fois.",
            ],
            "works_on": [
                "Vos déclencheurs précis, si vous les nommez : le café du matin, la voiture, le stress au travail.",
                "Traverser l'envie comme une vague qui monte et redescend, au lieu d'une exigence à satisfaire.",
                "Votre raison d'arrêter, dans vos mots : la santé, l'argent, vos enfants, le souffle, la maîtrise.",
                "Le passage de « j'essaie d'arrêter » à quelqu'un qui ne fume pas.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent en pleine vigilance. Beaucoup "
                      "écoutent quotidiennement pendant les premières semaines — quand les signaux sont "
                      "les plus forts — puis gardent une séance enregistrée pour les jours difficiles.",
            "faq": [
                ("Une séance suffira-t-elle à me faire arrêter ?",
                 "Non. Onira accompagne une décision déjà prise ; ce n'est pas un traitement et aucune "
                 "revendication clinique n'est faite. Substituts nicotiniques, médicaments prescrits et "
                 "services d'aide à l'arrêt se discutent avec un médecin ou un pharmacien (en France, "
                 "Tabac info service, 39 89)."),
                ("Quand écouter ?",
                 "Idéalement avant les moments de la journée où les envies sont les plus fortes, et à "
                 "nouveau quand une journée difficile s'annonce."),
                ("Est-ce que ça marche aussi pour la vape ?",
                 "La structure est la même : écrivez ce que vous voulez réellement arrêter et la séance "
                 "est écrite autour de cela."),
            ],
        },
        "focus": {
            "slug": "concentration",
            "nav": "Concentration",
            "card": "Apaiser un esprit dispersé avant un travail qui demande de l'attention.",
            "title": "Hypnose pour se concentrer : auto-hypnose guidée | Onira",
            "desc": "Hypnose pour se concentrer : une séance d'auto-hypnose guidée, écrite à partir du "
                    "travail qui vous attend et narrée à voix haute. Peut fonctionner hors ligne.",
            "h1": "Hypnose pour se concentrer : l'auto-hypnose guidée",
            "lede": "Une séance plus courte et plus tonique pour dégager le bruit avant de réviser, "
                    "d'écrire ou de travailler longtemps.",
            "why_title": "Pourquoi l'hypnose aide à se concentrer",
            "why": [
                "Perdre le fil tient rarement à un manque d'attention, mais à un excès de choses qui la "
                "réclament : notifications, tâches à moitié faites, bruit de fond de tout ce que vous "
                "devriez faire par ailleurs. L'attention est déjà occupée — simplement pas par ce qui "
                "est devant vous.",
                "L'hypnose, dans sa définition la plus simple, est une attention focalisée et soutenue. "
                "La séance rétrécit volontairement le champ, met de côté ce qui n'est pas pour "
                "maintenant, et répète le fait de commencer — en général la partie la plus difficile "
                "d'une longue plage de travail.",
            ],
            "works_on": [
                "Le rétrécissement de l'attention à une seule tâche, le reste déposé pour une durée définie.",
                "La friction du démarrage, répétée jusqu'à ce que la première minute soit banale.",
                "Le retour à la tâche après une interruption, sans perdre le fil.",
                "Un travail précis, si vous le nommez : un examen, un chapitre, une livraison, une échéance.",
            ],
            "expect": "Écoutez une séance de concentration juste avant le travail lui-même. Elle se "
                      "termine en état d'éveil net, tourné vers l'action plutôt que somnolent, pour "
                      "enchaîner directement.",
            "faq": [
                ("Faut-il l'écouter en travaillant ?",
                 "Non : écoutez d'abord, travaillez ensuite. La séance demande votre attention ; la "
                 "tâche en a besoin après."),
                ("Est-ce utile pour réviser ?",
                 "C'est l'un des usages les plus fréquents. Nommer la matière et la date de l'examen "
                 "rend la séance nettement plus précise."),
                ("Puis-je la raccourcir ?",
                 "Les séances visent 15 à 30 minutes. Vous pouvez arrêter à tout moment, rien ne "
                 "casse si vous terminez plus tôt."),
            ],
        },
        "weight": {
            "slug": "perte-de-poids",
            "nav": "Poids",
            "card": "Travailler les habitudes et le rapport à la nourriture, pas les règles.",
            "title": "Auto-hypnose pour le poids et l'alimentation | Onira",
            "desc": "Auto-hypnose guidée pour le poids et les habitudes alimentaires, écrite sur votre "
                    "téléphone à partir de vos propres schémas, et narrée à voix haute.",
            "h1": "Auto-hypnose pour le poids et les habitudes alimentaires",
            "lede": "Une séance sur les moments qui entourent le fait de manger — la soirée, l'ennui, la "
                    "récompense — plutôt que sur ce qui serait autorisé.",
            "why_title": "Pourquoi l'hypnose est utilisée pour les habitudes alimentaires",
            "why": [
                "La plupart des prises alimentaires que l'on souhaite changer ne viennent pas de la "
                "faim. Ce sont des habitudes attachées à un moment : l'heure après le dîner, le trajet "
                "du retour, la fin d'une journée dure, le besoin d'occuper ses mains. Les règles n'y "
                "touchent pas, parce que le moment arrive avant toute décision.",
                "Une séance d'hypnose fait répéter ces moments autrement : remarquer le signal, le "
                "laisser passer, et construire un rapport plus calme à l'alimentation en général. "
                "L'accent est mis sur le comment et le pourquoi, pas sur la restriction.",
            ],
            "works_on": [
                "Le moment précis où l'habitude se déclenche, si vous le nommez : la soirée, le stress, l'ennui, la fête.",
                "Manger lentement et remarquer la satiété, plutôt que finir automatiquement.",
                "Distinguer l'appétit de la recherche de réconfort, sans faire de l'un ou l'autre un échec.",
                "Un discours intérieur plus stable, car l'autocritique alimente le cycle au lieu de le rompre.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent en pleine vigilance. Écouter à "
                      "heure régulière — souvent en fin d'après-midi, avant les heures les plus "
                      "difficiles — fonctionne mieux qu'écouter seulement après une mauvaise journée.",
            "faq": [
                ("Est-ce un régime ?",
                 "Non. Onira ne donne aucun conseil diététique, nutritionnel ou médical et ne fixe "
                 "aucune règle alimentaire. La séance travaille les habitudes et le rapport à "
                 "l'alimentation."),
                ("Est-ce que cela va me faire maigrir ?",
                 "Aucune promesse de ce type n'est faite. Le poids est un sujet médical : un médecin ou "
                 "un diététicien est le bon interlocuteur pour un plan."),
                ("Et en cas de trouble du comportement alimentaire ?",
                 "Adressez-vous à un professionnel plutôt qu'à un outil d'auto-assistance. Onira n'est "
                 "pas conçu pour les TCA et redirige les contenus qui vont dans cette direction."),
            ],
        },
        "fear": {
            "slug": "peurs-et-phobies",
            "nav": "Peurs et phobies",
            "card": "Répéter au calme l'avion, la route ou le vide, avant d'y être.",
            "title": "Auto-hypnose pour les peurs et les phobies | Onira",
            "desc": "Hypnose guidée contre la peur de l'avion, de conduire ou du vide, écrite sur "
                    "votre téléphone à partir de la situation que vous affrontez. Même hors ligne.",
            "h1": "Auto-hypnose pour les peurs et les phobies",
            "lede": "Une séance construite autour d'une situation précise — le vol, l'ascenseur, "
                    "l'autoroute — répétée assez lentement pour que le corps cesse d'y voir une "
                    "urgence.",
            "why_title": "Pourquoi l'hypnose aide face à une peur précise",
            "why": [
                "Une peur ne se raisonne pas. La réaction arrive avant le raisonnement : la poitrine "
                "se serre, l'attention se rétrécit, et tout est terminé avant qu'une pensée sensée "
                "ait eu son tour. L'hypnose guidée travaille sur ce qui bouge en premier — un rythme "
                "lent et une respiration posée font sortir de l'état d'alerte, et un corps sorti de "
                "l'alerte ne réagit plus pareil au même déclencheur.",
                "Ensuite, la séance répète la scène au lieu de l'éviter. Vous passez la porte "
                "d'embarquement, le rond-point, l'ascenseur vitré, à une vitesse où vous restez "
                "calme. C'est cette répétition qui rend la situation réelle familière plutôt que "
                "soudaine.",
            ],
            "works_on": [
                "La montée physique — souffle, poitrine, mains — ralentie délibérément avant la scène.",
                "L'évitement lui-même : la situation rétrécit à chaque fois qu'elle est traversée au calme.",
                "Un point d'ancrage utilisable sur le moment : une respiration, un mot, un geste.",
                "Votre situation, si vous l'écrivez : un vol le mois prochain, un examen de conduite, un tunnel.",
            ],
            "expect": "Les séances durent 15 à 30 minutes. Vous restez conscient du début à la fin, "
                      "et la séance se termine toujours par un retour net à la vigilance — elle "
                      "s'utilise donc le matin même du vol, pas seulement la veille. Au casque, "
                      "dans un endroit où vous ne serez pas dérangé.",
            "faq": [
                ("L'auto-hypnose peut-elle guérir une phobie ?",
                 "Non. La relaxation guidée et la répétition mentale sont un outil d'auto-assistance, "
                 "utile pour une peur du quotidien. Une phobie qui limite votre vie se traite avec "
                 "un professionnel, souvent très efficacement : c'est là qu'il faut aller."),
                ("Puis-je écouter pendant le vol ?",
                 "Oui, et beaucoup le font. La séance se termine par un retour à la vigilance, elle "
                 "convient donc avant comme pendant — mais jamais en conduisant, même une séance "
                 "sur la conduite."),
                ("Dois-je décrire ce qui me fait peur ?",
                 "Non, le thème suffit. Si vous le décrivez, la répétition devient plus précise — et "
                 "cela peut rester sur votre téléphone, puisque le modèle peut tourner en local."),
            ],
        },
        "letting_go": {
            "slug": "oublier-une-personne",
            "nav": "Tourner la page",
            "card": "Cesser de rejouer la même conversation en boucle.",
            "title": "Auto-hypnose pour oublier une personne | Onira",
            "desc": "Hypnose guidée pour tourner la page après une rupture, écrite sur votre "
                    "téléphone à partir de ce qui vous revient en tête. Gratuite, même hors ligne.",
            "h1": "Auto-hypnose pour tourner la page",
            "lede": "Une séance pour le moment où la personne est partie mais où votre tête, elle, "
                    "continue la conversation.",
            "why_title": "Pourquoi l'hypnose aide à passer à autre chose",
            "why": [
                "Ce qui use, après une rupture, ce n'est pas le souvenir : c'est la répétition. La "
                "même scène revient, la même phrase, la réponse que vous auriez dû donner. Chaque "
                "passage rouvre la chose au lieu de la refermer, et décider d'arrêter d'y penser "
                "revient à y penser encore.",
                "Une séance guidée ne cherche pas à effacer quelqu'un — ce n'est pas possible, et "
                "ce n'est pas le but. Elle réduit la charge attachée au souvenir : dans un état "
                "calme, la scène est revisitée à distance, plus lentement, jusqu'à ce qu'elle "
                "cesse de déclencher la même réaction. Le souvenir reste, l'aiguillon s'émousse.",
            ],
            "works_on": [
                "La rumination du soir, quand la même conversation recommence dès que le silence tombe.",
                "L'envie de vérifier son profil, traitée comme une habitude et pas comme une faiblesse.",
                "Le retour de l'attention vers vous : ce que vous voulez, indépendamment de cette personne.",
                "Une scène précise, si vous l'écrivez : le dernier échange, un lieu, une date qui revient.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent par un retour à la "
                      "vigilance. Les premières remuent parfois un peu — c'est normal quand le "
                      "sujet est récent. Si une séance vous fait du bien, enregistrez-la et "
                      "réécoutez la même : la répétition fait ici l'essentiel du travail.",
            "faq": [
                ("Est-ce que je vais oublier la personne ?",
                 "Non, et ce serait une mauvaise promesse. Ce qui change, c'est l'intensité : le "
                 "souvenir revient moins souvent et pèse moins lourd. C'est ce que fait le temps, "
                 "en un peu plus dirigé."),
                ("Et si c'est un deuil et pas une rupture ?",
                 "Les séances peuvent apaiser les nuits difficiles, mais un deuil n'est pas une "
                 "chose à traiter avec une application. Un accompagnement humain compte davantage, "
                 "et Onira n'est pas écrit pour cela."),
                ("Faut-il écrire son nom ?",
                 "Ce n'est pas nécessaire, le thème suffit. Avec la génération en local, ce que vous "
                 "écrivez ne quitte jamais le téléphone ; avec Onira Cloud, seulement si vous "
                 "acceptez, rien n'est conservé."),
            ],
        },
        "motivation": {
            "slug": "motivation-et-energie",
            "nav": "Motivation",
            "card": "Commencer enfin ce que vous repoussez depuis une semaine.",
            "title": "Auto-hypnose pour la motivation et l'énergie | Onira",
            "desc": "Hypnose guidée contre la procrastination et les coups de fatigue, écrite sur "
                    "votre téléphone à partir de la tâche que vous évitez. Gratuite, même hors ligne.",
            "h1": "Auto-hypnose pour la motivation et l'énergie",
            "lede": "Une séance sur le fait de commencer — les dix minutes qui précèdent la tâche, "
                    "là où la motivation se gagne ou se perd.",
            "why_title": "Pourquoi l'hypnose aide contre la procrastination",
            "why": [
                "Repousser n'est presque jamais de la paresse. C'est l'évitement d'une sensation "
                "attachée à la tâche : ce sera ennuyeux, cela va montrer le retard accumulé, ce ne "
                "sera pas assez bien. La tâche est repoussée parce que la sensation l'est — et la "
                "sensation grossit à chaque heure d'attente.",
                "Une séance s'occupe de la sensation plutôt que de vous sermonner sur la tâche. "
                "Dans un état calme, le démarrage est répété en détail : s'asseoir, ouvrir le "
                "dossier, faire le premier petit geste. Une fois le démarrage répété, c'est lui "
                "qui cesse d'être le passage difficile.",
            ],
            "works_on": [
                "Le blocage d'avant le début, répété comme une séquence que vous avez déjà traversée.",
                "L'énergie plate de l'après-midi, traitée comme une tension et non comme un manque de volonté.",
                "Le tout ou rien : l'idée qu'une tâche doit être parfaite ou ne pas être commencée.",
                "Une tâche précise, si vous l'écrivez : la déclaration, la salle de sport, le message en retard.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent volontairement par un "
                      "retour net à la vigilance : c'est un thème à utiliser avant la tâche, pas au "
                      "coucher. Beaucoup en enregistrent une et la rejouent en début de journée.",
            "faq": [
                ("Une séance suffit-elle à me rendre productif ?",
                 "Non, et un outil qui le promet exagère. Ce qu'une séance fait de façon fiable, "
                 "c'est abaisser une fois la résistance à commencer ; c'est en le refaisant que "
                 "l'habitude change."),
                ("L'hypnose peut-elle régler un manque d'énergie ?",
                 "La relaxation aide quand la fatigue est surtout de la tension ou du mauvais "
                 "sommeil. Un épuisement qui dure est d'abord une question médicale, à poser à un "
                 "médecin plutôt qu'à une application."),
                ("Est-ce utile pour se motiver à faire du sport ?",
                 "Oui. Répéter le démarrage — mettre les chaussures, sortir — fonctionne mieux que "
                 "répéter la séance elle-même, et c'est ainsi que le thème est écrit. Pour la "
                 "préparation mentale d'une compétition, voyez [hypnose et sport](/fr/hypnose/sport/)."),
            ],
        },
        "pain": {
            "slug": "douleur",
            "nav": "Douleur",
            "card": "Desserrer la crispation et l'appréhension qui amplifient la douleur.",
            "title": "Auto-hypnose et douleur — écrite pour vous | Onira",
            "desc": "Auto-hypnose guidée en complément de votre traitement : moins de crispation, "
                    "moins d'appréhension, des nuits plus simples. Un confort, pas une cure.",
            "h1": "Auto-hypnose pour vivre avec la douleur",
            "lede": "Une séance pour ce qui, dans la douleur, n'est pas la lésion elle-même : la "
                    "crispation, l'appréhension de la prochaine crise, et les nuits qu'elle prend.",
            "why_title": "Ce que l'hypnose peut et ne peut pas faire sur la douleur",
            "why": [
                "Une douleur n'est jamais seulement un signal du corps. La place qu'elle prend dans "
                "l'attention, la tension avec laquelle on se protège autour d'elle, la crainte de la "
                "prochaine crise : tout cela change son intensité vécue. Ce sont ces parties-là qu'une "
                "séance guidée peut atteindre, et c'est souvent ce qui sépare une journée difficile "
                "d'une journée impossible.",
                "Ce qu'elle ne fait pas, c'est supprimer la cause. Ce thème est écrit comme un "
                "accompagnement de votre traitement, jamais comme un remplacement, et il n'est pas une "
                "raison de sauter un rendez-vous ou de modifier une prescription. Une douleur nouvelle, "
                "qui s'aggrave ou qui reste inexpliquée relève d'abord d'un médecin.",
            ],
            "works_on": [
                "La protection réflexe et les tensions musculaires qui s'installent autour d'une zone douloureuse.",
                "L'endormissement quand la douleur ramène sans cesse l'attention vers elle.",
                "L'anticipation de la prochaine crise, qui crispe tout avant même qu'elle arrive.",
                "La place de la douleur dans la journée : en bordure de l'attention plutôt qu'au centre.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent en état de veille. Ce que les "
                      "gens décrivent est le plus souvent partiel et temporaire — baisser le volume "
                      "plutôt que l'éteindre — et cela vient avec la répétition, pas en une fois.",
            "faq": [
                ("L'hypnose peut-elle guérir ma douleur ?",
                 "Non, et tout ce qui prétend le contraire vous vend quelque chose. La relaxation et la "
                 "suggestion sont couramment utilisées en accompagnement d'un suivi médical pour rendre "
                 "la douleur plus vivable. Onira est un outil de relaxation en ce sens : un complément, "
                 "pas un traitement."),
                ("Vais-je quand même la sentir ?",
                 "Très probablement oui. L'objectif réaliste est qu'elle prenne moins de place : moins "
                 "de tension autour, moins d'appréhension avant, plus de place pour le reste."),
                ("Est-ce compatible avec mes médicaments ?",
                 "Une séance n'interagit avec rien de ce que vous prenez. Ce qui compte, c'est de ne "
                 "jamais diminuer ni arrêter un traitement prescrit parce qu'une séance a soulagé : "
                 "cette décision appartient à celui qui l'a prescrit."),
                ("Et pour la migraine ?",
                 "La tension et l'anticipation autour de la crise sont accessibles ; la crise elle-même "
                 "est un phénomène neurologique et une affaire médicale. N'utilisez pas une séance à la "
                 "place d'un traitement qui fonctionne pour vous."),
            ],
        },
        "ibs": {
            "slug": "syndrome-intestin-irritable",
            "nav": "Intestin irritable",
            "card": "Apaiser la boucle intestin-cerveau qui entretient les crises.",
            "title": "Auto-hypnose et syndrome de l'intestin irritable | Onira",
            "desc": "Auto-hypnose guidée sur le versant stress du SII : ventre plus calme, moins "
                    "d'anticipation, journées plus simples. Un complément, pas un traitement.",
            "h1": "Auto-hypnose et syndrome de l'intestin irritable",
            "lede": "Une séance pour la boucle où le stress aggrave les symptômes et où les symptômes "
                    "nourrissent le stress — la part du SII qui répond au calme.",
            "why_title": "Pourquoi la relaxation atteint l'intestin",
            "why": [
                "L'intestin et le système nerveux dialoguent en permanence. C'est pour cela qu'une "
                "semaine tendue se lit dans la digestion, et que la peur d'une crise au mauvais moment "
                "suffit parfois à la déclencher. La relaxation guidée agit directement sur cet axe : "
                "elle fait baisser l'état d'alerte qui entretient la boucle.",
                "Soyons précis, car la distinction compte : l'hypnothérapie dirigée vers l'intestin est "
                "une option reconnue dans la prise en charge du SII, recommandée par les "
                "recommandations cliniques lorsque d'autres approches n'ont pas suffi — mais c'est un "
                "protocole structuré, mené par un thérapeute formé. Onira n'est pas ce protocole. C'est "
                "un outil de relaxation qui travaille sur le même axe du stress, en accompagnement de "
                "votre suivi et non à sa place.",
            ],
            "works_on": [
                "L'anticipation : organiser sa journée autour des toilettes, et ce que cela coûte.",
                "Les tensions abdominales et la respiration bloquée pendant une crise.",
                "Le sommeil, qui souffre dans les deux sens quand les symptômes sont actifs.",
                "Une situation précise, si vous la nommez : un long trajet, un restaurant, une journée au bureau.",
            ],
            "expect": "Les séances durent 15 à 30 minutes. Les symptômes digestifs évoluent lentement : "
                      "jugez sur plusieurs semaines d'usage régulier, pas sur une séance.",
            "faq": [
                ("Est-ce la même chose que l'hypnothérapie dirigée vers l'intestin ?",
                 "Non. Celle-ci est un programme structuré avec un thérapeute formé, en général "
                 "plusieurs séances sur deux ou trois mois. Onira écrit des séances de relaxation à "
                 "partir de ce que vous décrivez. Si vous voulez le protocole clinique, demandez une "
                 "orientation à votre médecin."),
                ("Faut-il un diagnostic d'abord ?",
                 "Oui. Des symptômes digestifs ont de nombreuses causes et certaines doivent être "
                 "explorées : saignements, perte de poids inexpliquée, changement durable du transit "
                 "habituel relèvent d'un médecin, pas d'une application."),
                ("Puis-je l'utiliser pendant une crise ?",
                 "Oui, et beaucoup le font. Installez-vous là où personne ne vous dérangera, et voyez-le "
                 "comme un moyen de desserrer la tension autour de l'épisode plutôt que de l'arrêter."),
            ],
        },
        "emotional_recovery": {
            "slug": "apaisement-emotionnel",
            "nav": "Apaisement",
            "card": "Se reposer après un moment dur, sans le revivre.",
            "title": "Auto-hypnose et apaisement émotionnel | Onira",
            "desc": "Auto-hypnose guidée pour l'après-coup : nuits plus calmes, moins de ruminations, "
                    "journées plus stables. Un outil de relaxation, pas une thérapie du trauma.",
            "h1": "Auto-hypnose pour l'apaisement émotionnel",
            "lede": "Une séance pour l'après-coup : quand l'épreuve est passée mais que le sommeil, les "
                    "nerfs et l'attention n'ont pas encore suivi.",
            "why_title": "Apaiser l'après-coup, sans le rouvrir",
            "why": [
                "Après quelque chose de difficile, le corps reste souvent en tension longtemps après "
                "l'événement. Cela se traduit par un sommeil haché, de l'irritabilité, des pensées qui "
                "reviennent en boucle le soir, des sursauts qui ne se calment pas. Ce sont des "
                "répliques ordinaires, et elles répondent bien à un calme délibéré.",
                "Ces séances sont écrites pour apaiser cet état, pas pour retourner dans ce qui l'a "
                "causé. Elles ne vous demanderont pas de revisiter un souvenir ni de raconter ce qui "
                "s'est passé. Ce travail-là existe, il aide, et il se fait avec un professionnel formé "
                "qui peut vous accompagner pendant — pas seul avec un téléphone.",
            ],
            "works_on": [
                "Un sommeil qui s'est cassé après une période difficile et n'est pas revenu.",
                "Les ruminations du soir : la même scène qui repasse sans se résoudre.",
                "Un corps qui reste en alerte : poitrine serrée, mâchoire crispée, sursauts au moindre bruit.",
                "Traverser des journées ordinaires pendant que quelque chose de lourd se dépose encore.",
            ],
            "expect": "Les séances durent 15 à 30 minutes et se terminent toujours par un retour complet "
                      "à l'état de veille. Si une séance vous laisse plus en détresse qu'apaisé, "
                      "arrêtez de l'utiliser et parlez-en à quelqu'un de qualifié.",
            "faq": [
                ("Cela peut-il traiter un trauma ou un état de stress post-traumatique ?",
                 "Non, et ce n'est pas écrit pour essayer. Les reviviscences, les cauchemars, la "
                 "dissociation ou un évitement qui organise votre vie se soignent — auprès d'un "
                 "clinicien formé au psychotraumatisme. Onira est un outil de relaxation pour "
                 "l'après-coup, à utiliser à côté de cette aide si vous l'avez."),
                ("Une séance va-t-elle me faire remonter des souvenirs ?",
                 "Ce n'est pas sa conception, et elle ne vous invitera pas à aller en chercher. "
                 "L'hypnose n'est d'ailleurs pas un moyen fiable de retrouver des souvenirs — un "
                 "résultat bien établi, et l'une des raisons pour lesquelles ce thème reste sur "
                 "l'apaisement du présent plutôt que sur l'exploration du passé."),
                ("Et si je me sens moins bien pendant une séance ?",
                 "Arrêtez, ouvrez les yeux, revenez dans la pièce. Cette réaction est un signal qu'il "
                 "vaut mieux travailler avec une personne qu'avec une application, et elle mérite "
                 "d'être prise au sérieux plutôt que forcée."),
                ("Le deuil, est-ce la même chose ?",
                 "Assez proche pour que le thème convienne. Les séances peuvent stabiliser les journées "
                 "et les nuits ; elles ne raccourciront pas un deuil, et ce n'est pas leur rôle."),
            ],
        },
        "anger": {
            "slug": "colere",
            "nav": "Colère",
            "card": "Faire retomber la chaleur avant de réagir.",
            "title": "Auto-hypnose contre la colère et l'irritabilité | Onira",
            "desc": "Auto-hypnose guidée pour apaiser la colère et les accès d'irritation : calmer le "
                    "corps, puis répéter une réaction plus lente. Privée, gratuite, même hors ligne.",
            "h1": "Auto-hypnose contre la colère et l'irritabilité",
            "lede": "Une séance pour les secondes qui précèdent l'explosion : la chaleur, la mâchoire "
                    "serrée, la phrase qu'on regrettera. Écrite autour de ce qui vous met hors de vous.",
            "why_title": "Pourquoi une répétition au calme aide face à la colère",
            "why": [
                "La colère ne commence pas au moment où l'on crie. Le corps est déjà tendu, la "
                "mâchoire serrée, le souffle court, et quand on s'en aperçoit la réaction est lancée. "
                "C'est le pire moment pour essayer de se raisonner.",
                "Une séance guidée agit plus tôt. Elle fait d'abord baisser la tension de fond, car "
                "un corps calme laisse moins de prise, puis elle vous fait parcourir votre déclencheur "
                "habituel avec une réponse plus lente. Répétée au repos, cette réponse finit par "
                "arriver avant la réaction automatique.",
            ],
            "works_on": [
                "Faire baisser la tension de fond qui rend les petites choses énormes.",
                "Les premiers signes dans le corps (chaleur, mâchoire, épaules), seul repère sur lequel on peut encore agir.",
                "Un déclencheur précis si vous le tapez : les embouteillages, un collègue, un enfant, un message.",
                "La pause elle-même, répétée jusqu'à ce qu'elle vienne sans effort.",
            ],
            "expect": "Les séances durent environ 15 à 30 minutes et se terminent par un retour à "
                      "l'éveil complet. Le calme se sent tout de suite ; un changement de réaction "
                      "demande des semaines de répétition, pas une séance.",
            "faq": [
                ("L'auto-hypnose peut-elle soigner la colère ?",
                 "Non. C'est un outil de relaxation qui peut aider à repérer la montée. Si la colère "
                 "vous amène à faire du mal à quelqu'un ou à vous-même, ou vous échappe, parlez-en à "
                 "un professionnel : Onira n'est pas un traitement."),
                ("Puis-je l'utiliser pour mon conjoint ou mon enfant ?",
                 "Une séance s'adresse à la personne qui écoute et ne fonctionne que si elle le "
                 "choisit. Ce n'est pas un moyen de changer quelqu'un d'autre."),
                ("Combien de temps avant de voir une différence ?",
                 "La plupart des gens se sentent plus calmes dès la première séance. Une autre "
                 "réaction sur le moment demande de la répétition : comptez quelques semaines."),
            ],
        },
        "burnout": {
            "slug": "burn-out",
            "nav": "Burn-out",
            "card": "Reprendre un peu de terrain quand le travail vous a vidé.",
            "title": "Auto-hypnose contre le burn-out et l'épuisement | Onira",
            "desc": "Auto-hypnose guidée pour l'état fatigué mais tendu du burn-out : vrai repos, "
                    "déconnexion du travail, sommeil. Un outil de détente, pas un soin. Même hors ligne.",
            "h1": "Auto-hypnose contre le burn-out et l'épuisement",
            "lede": "Une séance pour quand le repos ne repose plus : les soirées fatiguées mais "
                    "tendues, le travail qui vous suit à la maison, le sommeil qui ne répare rien.",
            "why_title": "Ce qu'une séance peut et ne peut pas faire pour le burn-out",
            "why": [
                "Le burn-out ne se règle pas avec une technique. Il vient d'une charge, et c'est la "
                "charge qu'il faut changer. Ce qu'une séance guidée peut offrir, c'est un moment "
                "fiable chaque jour où l'on ne vous demande rien, ce qui est plus difficile qu'il n'y "
                "paraît quand l'esprit déroule la liste des tâches.",
                "Elle est écrite en complément du reste de votre récupération, jamais à sa place. Si "
                "vous n'arrivez plus à fonctionner, si le sommeil est détruit depuis des semaines ou "
                "si vous vous sentez sans espoir, voyez d'abord un médecin.",
            ],
            "works_on": [
                "Couper du travail en fin de journée au lieu de l'emporter au lit.",
                "S'endormir quand l'esprit rejoue la journée.",
                "Laisser le corps sortir de son état d'alerte permanent.",
                "Quelques minutes protégées où rien n'est à décider.",
            ],
            "expect": "Les séances durent 15 à 30 minutes, et une courte peut s'écouter pendant une "
                      "pause. On décrit surtout se sentir plus reposé un moment, et cela s'additionne "
                      "avec l'usage quotidien. Cela ne remplace ni l'arrêt de travail ni une discussion "
                      "sur la charge.",
            "faq": [
                ("L'hypnose peut-elle guérir un burn-out ?",
                 "Non. Elle peut aider à se reposer et mieux dormir pendant que l'on s'occupe des "
                 "causes. Onira est un outil de relaxation, pas un traitement."),
                ("Quand consulter un médecin ?",
                 "Si l'épuisement dure depuis des semaines, si vous ne pouvez plus travailler ni "
                 "prendre soin de vous, ou si le moral baisse, consultez un médecin ou un "
                 "psychologue. N'attendez pas qu'une séance règle le problème."),
                ("Puis-je l'écouter pendant la journée de travail ?",
                 "Oui, dans un endroit calme. Pas au volant ni pendant une activité qui demande de l'attention."),
            ],
        },
        "night_waking": {
            "slug": "reveil-nocturne",
            "nav": "Réveils nocturnes",
            "card": "Se rendormir après un réveil à 3 heures du matin.",
            "title": "Auto-hypnose contre les réveils nocturnes | Onira",
            "desc": "Une séance guidée pour les réveils en pleine nuit et le sommeil qui ne revient "
                    "pas : baisser la vigilance, oublier l'horloge, se rendormir. Même hors ligne.",
            "h1": "Auto-hypnose contre les réveils nocturnes",
            "lede": "Une séance pour le réveil de 3 heures : la pensée qui tourne, l'horloge qu'on ne "
                    "peut s'empêcher de regarder, l'angoisse du matin.",
            "why_title": "Pourquoi le plus dur est de se rendormir",
            "why": [
                "Se réveiller brièvement la nuit est normal. Ce qui garde éveillé, c'est ce qui suit : "
                "regarder l'heure, compter les heures restantes, devenir un peu plus alerte à chaque "
                "calcul. L'effort pour dormir est justement ce qui réveille.",
                "Une séance conçue pour le milieu de la nuit est lente et basse, volontairement. Elle "
                "donne à l'attention un endroit doux où se poser, enlève la pression de dormir et ne "
                "vous demande rien.",
            ],
            "works_on": [
                "Lâcher l'horloge et l'arithmétique du sommeil qui reste.",
                "Apaiser la pensée qui a causé le réveil.",
                "Détendre le corps sans lui demander d'essayer.",
                "Se rendormir sans être ramené à l'éveil à la fin.",
            ],
            "expect": "Gardez le volume bas et le téléphone écran vers le bas. Les séances s'écoutent "
                      "jusqu'au bout ou jusqu'à l'endormissement. Plusieurs semaines de la même "
                      "routine comptent plus qu'une seule nuit.",
            "faq": [
                ("Puis-je m'endormir pendant la séance ?",
                 "C'est le but. Une séance de sommeil est écrite pour que vous puissiez vous laisser "
                 "glisser, et rien n'est perdu si c'est le cas."),
                ("Et si je me réveille à la même heure chaque nuit ?",
                 "Un schéma régulier mérite d'être signalé à un médecin, surtout avec des ronflements "
                 "forts, des douleurs ou une fatigue en journée. Une séance peut adoucir le réveil, "
                 "pas le diagnostiquer."),
                ("Dois-je regarder mon téléphone à 3 heures du matin ?",
                 "Baissez la luminosité, lancez la séance et posez le téléphone écran vers le bas. Évitez tout le reste."),
            ],
        },
    },
}

# ---------------------------------------------------------------- Spanish ----

ES = {
    "code": "es",
    "label": "ES",
    "name": "Español",
    "base": "es",
    "theme_dir": "hipnosis",
    "privacy_slug": "privacidad",
    "ui": {
        "home_name": "Onira",
        "home_crumb": "Inicio",
        "badge_alt": "Disponible en Google Play",
        "cta_note": "Gratis, sin cuenta, sin suscripción. Compra única para quitar los anuncios.",
        "how_title": "Cómo compone Onira tu sesión",
        "how_steps": [
            "Eliges un tema y, si quieres, escribes una o dos frases sobre lo que te pasa realmente.",
            "Un modelo de IA escribe el guion: inducción, profundización, imágenes, sugestiones, anclaje y una vuelta clara al estado de alerta. Puede funcionar por completo en tu teléfono, sin conexión, o en Onira Cloud si lo prefieres.",
            "La narración empieza en cuanto está lista la apertura y el resto se sigue escribiendo mientras escuchas: una sesión completa de 15 a 30 minutos arranca en segundos.",
            "Guarda una sesión que te haya gustado y repite la misma narración cuando quieras.",
        ],
        "works_title": "En qué trabaja la sesión",
        "expect_title": "Qué esperar",
        "faq_title": "Preguntas frecuentes",
        "privacy_title": "Privado por diseño",
        "privacy_body": "Todo puede quedarse en tu teléfono, [si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/): "
                        "Onira ejecuta su modelo en el dispositivo, sin conexión, y entonces el tema que eliges, lo que escribes y la "
                        "sesión que recibes nunca se envían. Si lo prefieres, Onira Cloud escribe la "
                        "sesión en el servidor de Onira, solo con tu permiso, y el texto no se guarda. "
                        "En ambos casos, sin cuenta.",
        "privacy_link": "Leer la política de privacidad",
        "safety_title": "No es un tratamiento médico",
        "safety_body": "Onira es una herramienta de relajación y autohipnosis. No es terapia, ni consejo "
                       "médico o psiquiátrico, ni un sustituto de la atención profesional o de los "
                       "servicios de emergencia. Si estás en peligro o en crisis, contacta con una línea "
                       "de atención o el número de emergencias local (en España, el 024).",
        "related_title": "Otros temas",
        "foot_tag": "Onira — sesiones de hipnosis escritas para ti, incluso sin conexión.",
        "foot_privacy": "Privacidad",
        "foot_play": "Google Play",
        "head_cta": "Obtener la app",
        "langs_label": "Idioma",
        "features": ["Escribe una sesión de autohipnosis personal a partir de lo que escribes", "Narrada en voz alta, de 15 a 30 minutos", "Puede funcionar sin conexión, en el dispositivo", "Temas de sueño, ansiedad, estrés, confianza y más", "Gratis, sin cuenta"],
        "screens_title": "Dentro de la app",
        "screens": [
            ("home", "La pantalla de inicio de Onira por la noche: cielo nocturno, una sesión de sueño propuesta, los temas en fichas de colores",
             "Por la noche, la app pasa a la noche y te propone una sesión de sueño."),
            ("day", "La pantalla de inicio de Onira por la mañana, con colores de amanecer",
             "Los colores siguen tu día: amanecer, cielo despejado, noche."),
            ("custom", "La pantalla Mi sesión con una frase escrita",
             "Cuenta con tus palabras lo que pasa."),
            ("session", "Una sesión en marcha, con el indicador de fase",
             "La sesión se narra sola, de la inducción a una vuelta clara."),
            ("privacy", "Nada sale del teléfono sin tu permiso",
             "Sin cuenta. En el dispositivo funciona sin conexión; Onira Cloud solo si aceptas."),
        ],
    },
    "home": {
        "news_title": "Novedades de Onira 0.18",
        "news": [
            "Onira ahora habla portugués de Brasil y alemán, con su propia voz de hipnosis en cada idioma: suave y lenta, cambia de tono a medida que la sesión se hace más profunda.",
            "En el primer inicio la app arranca en el idioma del teléfono.",
        ],
        "title": "Onira — Sesiones de autohipnosis escritas para ti",
        "desc": "Onira escribe una sesión de hipnosis personal en tu teléfono y la narra en voz alta: "
                "sueño, ansiedad, estrés, confianza. Puede funcionar sin conexión.",
        "h1": "Sesiones de autohipnosis escritas para ti, en tu teléfono",
        "lede": "Casi todas las apps de hipnosis te dan la misma grabación que a los demás. Onira escribe "
                "una sesión para tu situación, en el momento, con un modelo de IA que puede funcionar "
                "íntegramente en tu dispositivo, y luego te la narra mientras cierras los ojos.",
        "intro": [
            "La hipnosis guiada funciona mejor cuando las palabras encajan con lo que realmente llevas "
            "encima. Una grabación pensada para todo el mundo tiene que ser vaga; una sesión escrita a "
            "partir de la frase que acabas de escribir puede nombrar aquello que no te deja dormir y "
            "construir las imágenes alrededor.",
            "Esa es la idea de Onira. Eliges un tema, añades los detalles que quieras y un modelo de "
            "lenguaje de pesos abiertos, dentro de tu teléfono, escribe un guion completo siguiendo el "
            "arco clásico de una sesión de hipnoterapia.",
        ],
        "themes_title": "Elige un tema",
    },
    "themes": {
        "anxiety": {
            "slug": "ansiedad",
            "nav": "Ansiedad",
            "card": "Aflojar el pensamiento ansioso y calmar el cuerpo.",
            "title": "Autohipnosis para la ansiedad — escrita para ti | Onira",
            "desc": "Autohipnosis guiada para la ansiedad, escrita en tu teléfono a partir de lo que "
                    "realmente te preocupa y narrada en voz alta. Privada, gratis, sin suscripción.",
            "h1": "Autohipnosis para la ansiedad",
            "lede": "Una sesión guiada que primero frena el cuerpo y luego trabaja el propio pensamiento "
                    "ansioso, escrita alrededor de lo que de verdad te preocupa.",
            "why_title": "Por qué la hipnosis ayuda con la ansiedad",
            "why": [
                "La ansiedad mantiene ocupados dos sistemas a la vez: un cuerpo en alerta y una mente "
                "que ensaya lo que podría pasar. La hipnosis guiada se dirige al primero de forma "
                "directa — ritmo lento, voz pausada, respiración regular bajan el estado de alerta — y "
                "eso es justamente lo que permite aflojar el segundo.",
                "En ese estado de calma la sugestión funciona de otro modo. En lugar de discutir con un "
                "pensamiento ansioso, la sesión ofrece una versión más serena de la misma escena y te "
                "la hace ensayar, para que vuelva con menos carga.",
            ],
            "works_on": [
                "La tensión física — mandíbula, hombros, pecho, estómago — liberada por etapas.",
                "El bucle de anticipar lo peor, sustituido por una respuesta tranquila ya ensayada.",
                "Un anclaje para después: una respiración, una palabra o un gesto que recupera el estado de la sesión.",
                "Una preocupación concreta, si la escribes: una entrevista, un vuelo, una conversación que temes.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos. Estás consciente todo el tiempo — la "
                      "hipnosis es atención enfocada, no sueño ni pérdida de control — y la sesión "
                      "termina siempre con una vuelta clara al estado de alerta. Mejor con auriculares, "
                      "sentado o tumbado donde nadie te interrumpa.",
            "faq": [
                ("¿La autohipnosis funciona de verdad para la ansiedad?",
                 "La relajación guiada y la sugestión se usan habitualmente como herramienta de "
                 "autoayuda para la ansiedad y el estrés cotidianos, y a mucha gente le resultan "
                 "calmantes. Onira es una herramienta de relajación, no un tratamiento para un trastorno "
                 "de ansiedad: eso se consulta con un profesional."),
                ("¿Puedo usarla al acostarme?",
                 "Sí, aunque la sesión termina devolviéndote al estado de alerta. Si lo que quieres es "
                 "dormirte, el tema de sueño está escrito para eso."),
                ("¿Tengo que escribir algo personal?",
                 "No, basta con el tema. Y si escribes algo, puede quedarse en tu teléfono: con el "
                 "modelo local no se envía nada. Con Onira Cloud, solo si aceptas, se envía para "
                 "escribir la sesión y no se guarda."),
            ],
        },
        "sleep": {
            "slug": "sueno",
            "nav": "Sueño",
            "card": "Bajar revoluciones y dejar que el sueño llegue solo.",
            "title": "Autohipnosis para dormir — escrita para ti | Onira",
            "desc": "Hipnosis guiada para dormir, escrita en tu teléfono a partir de lo que te mantiene "
                    "despierto y narrada en voz alta. Puede funcionar sin conexión.",
            "h1": "Autohipnosis para dormir",
            "lede": "Una sesión lenta y poco estimulante para ese momento en el que ya estás en la cama y "
                    "tu cabeza no para.",
            "why_title": "Por qué la hipnosis ayuda a dormir",
            "why": [
                "Costar dormirse casi nunca es falta de cansancio. Suele ser una mente todavía en "
                "marcha: el día que se repite, el mañana que se planifica, la comprobación constante de "
                "si el sueño está llegando. Una sesión guiada le da a esa atención un sitio suave donde "
                "posarse, que es justo lo que el sueño necesita.",
                "El ritmo hace casi todo el trabajo: las frases se vuelven más lentas y suaves, las "
                "imágenes menos detalladas, y no hay nada que decidir ni que seguir de cerca. Mucha "
                "gente deja de escuchar conscientemente bastante antes del final, que es precisamente "
                "lo que se busca.",
            ],
            "works_on": [
                "Una relajación progresiva del cuerpo, de los pies hacia arriba, para soltar el día.",
                "El hábito de vigilar si ya te has dormido, sustituido por algo fácil de seguir.",
                "Imágenes repetitivas que frenan: una escalera que baja, agua que fluye, un pasillo largo y silencioso.",
                "Un motivo concreto por el que estás despierto, si lo escribes: una entrega, una conversación, despertarte a las 3.",
            ],
            "expect": "Baja el volumen y deja que la sesión suene. Dura entre 15 y 30 minutos; no hace "
                      "falta aguantar hasta el final y no hay nada que hacer si te duermes. Si una "
                      "sesión te va bien, guárdala y repite la misma cada noche.",
            "faq": [
                ("¿Me despertará al terminar?",
                 "Las sesiones de sueño están escritas para desvanecerse, no para devolverte al estado "
                 "de alerta. Si quieres un despertar claro, usa un tema de día. Para una siesta, la "
                 "[microsiesta](/es/hipnosis/microsiesta/) te despierta al cabo de unos veinte minutos."),
                ("¿Puedo usarla cada noche?",
                 "Sí. Las sesiones guardadas se repiten idénticas, y la familiaridad ayuda: la misma "
                 "narración acaba siendo una señal de que toca dormir."),
                ("¿Necesita conexión a internet?",
                 "No si las sesiones se escriben en tu teléfono: el modelo se descarga una vez y "
                 "después todo se genera y se narra sin conexión. Onira Cloud, la otra opción, "
                 "necesita conexión."),
            ],
        },
        "confidence": {
            "slug": "confianza-en-uno-mismo",
            "nav": "Confianza",
            "card": "Ensayar la versión de ti que ya sabes ser.",
            "title": "Autohipnosis para la confianza y la autoestima | Onira",
            "desc": "Autohipnosis guiada para la confianza, escrita en tu teléfono a partir de la "
                    "situación que tienes delante y narrada en voz alta. Privada y gratuita.",
            "h1": "Autohipnosis para la confianza en uno mismo",
            "lede": "Una sesión basada en el ensayo: verte resolviendo la situación con suficiente "
                    "detalle como para que deje de parecer hipotética.",
            "why_title": "Por qué la hipnosis ayuda con la confianza",
            "why": [
                "La confianza rara vez falta en general: falta en situaciones concretas. Hablar en una "
                "reunión, entrar en una sala, hacer una llamada. Esos momentos ya están muy ensayados, "
                "solo que en la dirección equivocada: los has imaginado saliendo mal muchas veces.",
                "Una sesión de hipnosis es ensayo estructurado en la otra dirección. En un estado "
                "relajado y enfocado recorres la situación saliendo bien — la postura, la voz, la "
                "primera frase — y esa versión gana algo de la nitidez que la versión ansiosa tenía "
                "gratis.",
            ],
            "works_on": [
                "Una situación concreta que se acerca, si la nombras: una presentación, una cita, una entrevista, una conversación difícil.",
                "La huella física de la seguridad: respiración, postura, hablar sin prisa.",
                "Recordar veces en las que ya lo resolviste bien, para que la prueba sea tuya.",
                "Un anclaje para el momento mismo, cuando no hay tiempo de una sesión entera.",
            ],
            "expect": "Las sesiones duran de 15 a 30 minutos y terminan con una vuelta clara al estado de "
                      "alerta, así que funcionan tanto la mañana misma como la noche anterior. Guarda la "
                      "sesión y repítela a medida que se acerque la fecha.",
            "faq": [
                ("¿Esto son solo afirmaciones positivas?",
                 "No. Una afirmación declara algo; una sesión de hipnosis construye una escena y te la "
                 "hace ensayar en estado relajado, algo que a la mayoría le cala mejor que repetir una "
                 "frase que todavía no se cree."),
                ("¿Cuánto detalle debo dar?",
                 "El que quieras. «Nervioso por la presentación del jueves ante doce personas» da una "
                 "sesión mucho más útil que «más confianza»."),
                ("¿Se guarda en algún sitio lo que escribo?",
                 "Solo en tu teléfono, y únicamente si guardas la sesión. Con Onira Cloud se envía "
                 "para escribir la sesión y no se guarda; en el dispositivo no se envía nada."),
            ],
        },
        "stress": {
            "slug": "estres",
            "nav": "Estrés",
            "card": "Bajar de un día exigente y recuperarte de verdad.",
            "title": "Autohipnosis para el estrés — escrita para ti | Onira",
            "desc": "Autohipnosis guiada para el estrés, escrita en tu teléfono a partir de la presión "
                    "que estás viviendo y narrada en voz alta. Privada, incluso sin conexión.",
            "h1": "Autohipnosis para el estrés",
            "lede": "Una sesión para el final de un día exigente: primero una liberación física "
                    "deliberada, y luego algo de distancia con lo que aprieta.",
            "why_title": "Por qué la hipnosis ayuda con el estrés",
            "why": [
                "El estrés sostenido deja el cuerpo preparado para actuar mucho después de que la "
                "exigencia haya pasado. Se nota en la mandíbula apretada, la respiración corta, la mecha "
                "corta, la dificultad para parar: una recuperación que nunca llega del todo porque nada "
                "señala que el día ha terminado.",
                "La sesión guiada es esa señal. Una narración lenta y una liberación física por etapas "
                "te sacan del estado de alerta, y las imágenes que vienen después te dan un punto de "
                "vista sobre la presión en lugar de vivirla desde dentro.",
            ],
            "works_on": [
                "Soltar por etapas la tensión acumulada: manos, mandíbula, hombros, respiración.",
                "Separar lo que es realmente urgente de lo que solo lo parece ahora mismo.",
                "Un punto de recuperación en el día, para que la presión no se acumule.",
                "Una fuente concreta de estrés, si la nombras: carga de trabajo, una mudanza, cuidar de alguien, dinero.",
            ],
            "expect": "Las sesiones duran de 15 a 30 minutos y terminan devolviéndote al estado de "
                      "alerta, así que encajan igual de bien en una pausa de mediodía, entre el trabajo "
                      "y la tarde, o antes de dormir.",
            "faq": [
                ("¿Con qué frecuencia debo usarla?",
                 "Tanto como te ayude. Mucha gente escucha una sesión diaria durante una temporada y "
                 "luego guarda una para los días exigentes."),
                ("¿En qué se diferencia del tema de ansiedad?",
                 "Las sesiones de estrés se centran en recuperarte de una presión real y continua; las "
                 "de ansiedad, en el bucle de anticipación y el miedo. Elige la que describa tu semana."),
                ("¿Puedo escucharla con auriculares en el tren?",
                 "Puedes, pero tómalo como relajación más que como sesión completa; nunca conduciendo ni "
                 "haciendo algo que requiera tu atención."),
            ],
        },
        "smoking": {
            "slug": "dejar-de-fumar",
            "nav": "Dejar de fumar",
            "card": "Apoyar una decisión ya tomada, ganas a ganas.",
            "title": "Autohipnosis para dejar de fumar — escrita para ti | Onira",
            "desc": "Autohipnosis guiada para acompañar el proceso de dejar de fumar, escrita en tu "
                    "teléfono a partir de tus propios detonantes y motivos, y narrada en voz alta.",
            "h1": "Autohipnosis para dejar de fumar",
            "lede": "Una sesión que trabaja el momento del deseo — el detonante, el ritual, tu motivo "
                    "para dejarlo — en lugar de la fuerza de voluntad.",
            "why_title": "Por qué se usa la hipnosis para dejar de fumar",
            "why": [
                "Fumar no se sostiene solo por la nicotina: se sostiene por el café, la salida a la "
                "calle, la llamada, el momento después de comer. Cada uno de esos instantes es una señal "
                "aprendida, y las señales aprendidas responden al ensayo, que es justo lo que ofrece una "
                "sesión de hipnosis.",
                "La sesión trabaja en dos frentes: ensaya la señal que llega y se va sin cigarrillo, y "
                "mantiene vivo tu propio motivo para dejarlo, de modo que la decisión no tenga que "
                "tomarse de nuevo bajo presión cada vez.",
            ],
            "works_on": [
                "Tus detonantes concretos, si los nombras: el café de la mañana, el coche, el estrés en el trabajo.",
                "Atravesar el deseo como una ola que sube y baja, en vez de una exigencia que hay que satisfacer.",
                "Tu motivo para dejarlo, con tus palabras: salud, dinero, tus hijos, el aire, el control.",
                "El cambio de «estoy intentando dejarlo» a alguien que no fuma.",
            ],
            "expect": "Las sesiones duran de 15 a 30 minutos y terminan plenamente despierto. Mucha gente "
                      "escucha a diario durante las primeras semanas — cuando las señales aprietan más — "
                      "y después guarda una sesión para los días difíciles.",
            "faq": [
                ("¿Una sesión me hará dejar de fumar?",
                 "No. Onira acompaña una decisión que ya has tomado; no es un tratamiento ni hace "
                 "ninguna afirmación clínica. Los sustitutos de nicotina, la medicación prescrita y los "
                 "servicios de deshabituación conviene consultarlos con un médico o farmacéutico."),
                ("¿Cuándo debo escucharla?",
                 "Idealmente antes de los momentos del día en que las ganas son más fuertes, y de nuevo "
                 "cuando se acerque un día difícil."),
                ("¿Sirve también para el vapeo?",
                 "La estructura es la misma: escribe lo que realmente quieres dejar y la sesión se "
                 "escribe alrededor de eso."),
            ],
        },
        "focus": {
            "slug": "concentracion",
            "nav": "Concentración",
            "card": "Ordenar una mente dispersa antes de un trabajo exigente.",
            "title": "Autohipnosis para la concentración | Onira",
            "desc": "Autohipnosis guiada para la concentración, escrita en tu teléfono a partir del "
                    "trabajo que tienes por delante, narrada en voz alta. Puede ir sin conexión.",
            "h1": "Autohipnosis para la concentración",
            "lede": "Una sesión más corta y más despierta para despejar el ruido antes de estudiar, "
                    "escribir o trabajar durante un buen rato.",
            "why_title": "Por qué la hipnosis ayuda a concentrarse",
            "why": [
                "Perder la concentración no suele ser falta de atención, sino exceso de cosas que la "
                "reclaman: notificaciones, tareas a medias, el zumbido de todo lo demás que deberías "
                "estar haciendo. La atención ya está puesta en algo; simplemente no en lo que tienes "
                "delante.",
                "La hipnosis es, en su definición más simple, atención enfocada y sostenida. La sesión "
                "estrecha el campo a propósito, aparta lo que no toca ahora y ensaya el empezar, que "
                "suele ser la parte más difícil de un tramo largo de trabajo.",
            ],
            "works_on": [
                "Estrechar la atención a una sola tarea y dejar el resto durante un tiempo definido.",
                "La fricción de arrancar, ensayada hasta que el primer minuto no tenga nada de especial.",
                "Volver a la tarea tras una interrupción sin perder el hilo.",
                "Un trabajo concreto, si lo nombras: un examen, un capítulo, una entrega, una fecha límite.",
            ],
            "expect": "Escucha una sesión de concentración justo antes del trabajo. Termina despierto y "
                      "con impulso, no adormilado, para que puedas pasar directamente a la tarea.",
            "faq": [
                ("¿Debo escucharla mientras trabajo?",
                 "No: escucha primero y trabaja después. La sesión pide tu atención; la tarea la "
                 "necesita a continuación."),
                ("¿Sirve para estudiar?",
                 "Es uno de los usos más frecuentes. Nombrar la asignatura y la fecha del examen hace "
                 "la sesión mucho más concreta."),
                ("¿Puedo hacerla más corta?",
                 "Las sesiones apuntan a 15-30 minutos. Puedes parar cuando quieras; no se rompe nada "
                 "si terminas antes."),
            ],
        },
        "weight": {
            "slug": "perdida-de-peso",
            "nav": "Peso",
            "card": "Trabajar los hábitos y la relación con la comida, no las reglas.",
            "title": "Autohipnosis para el peso y los hábitos alimentarios | Onira",
            "desc": "Autohipnosis guiada para el peso y los hábitos alimentarios, escrita en tu teléfono "
                    "a partir de tus propios patrones y narrada en voz alta.",
            "h1": "Autohipnosis para el peso y los hábitos alimentarios",
            "lede": "Una sesión sobre los momentos que rodean el comer — la noche, el aburrimiento, la "
                    "recompensa — más que sobre lo que estaría permitido.",
            "why_title": "Por qué se usa la hipnosis para los hábitos alimentarios",
            "why": [
                "Casi todo lo que la gente quiere cambiar de su forma de comer no nace del hambre. Es un "
                "hábito pegado a un momento: la hora después de cenar, la vuelta a casa, el final de un "
                "día duro, tener algo que hacer con las manos. Las reglas no llegan ahí, porque el "
                "momento aparece antes que cualquier decisión.",
                "Una sesión de hipnosis ensaya esos momentos de otra manera: notar la señal, dejarla "
                "pasar y construir una relación más tranquila con la comida en general. El énfasis está "
                "en el cómo y el porqué, no en la restricción.",
            ],
            "works_on": [
                "El momento exacto en que se dispara el hábito, si lo nombras: la noche, el estrés, el aburrimiento, una celebración.",
                "Comer despacio y notar la saciedad en lugar de terminar en automático.",
                "Separar el apetito de la búsqueda de consuelo, sin convertir ninguno en un fracaso.",
                "Un tono interno más estable, porque la autocrítica alimenta el ciclo en vez de romperlo.",
            ],
            "expect": "Las sesiones duran de 15 a 30 minutos y terminan plenamente despierto. Escuchar a "
                      "una hora constante — mucha gente elige el final de la tarde, antes de las horas "
                      "más difíciles — funciona mejor que escuchar solo después de un mal día.",
            "faq": [
                ("¿Esto es una dieta?",
                 "No. Onira no da ningún consejo dietético, nutricional ni médico, y no fija reglas "
                 "sobre la comida. Trabaja los hábitos y la relación con el comer."),
                ("¿Voy a adelgazar con esto?",
                 "No se promete nada de eso. El peso es un asunto médico: un médico o un dietista es el "
                 "lugar adecuado para un plan."),
                ("¿Y si tengo antecedentes de trastorno alimentario?",
                 "Habla con un profesional en lugar de usar una herramienta de autoayuda. Onira no está "
                 "diseñada para los TCA y redirige el contenido que va en esa dirección."),
                ("¿Sirve la hipnosis para no tener hambre?",
                 "Puede ayudar con el hambre ligada al hábito, al aburrimiento o a la noche, que es de lo que trata la sesión; no sustituye una pauta de nutrición ni cambia el hambre fisiológica. Es una herramienta de relajación, no un tratamiento para el peso."),
            ],
        },
        "fear": {
            "slug": "miedos-y-fobias",
            "nav": "Miedos y fobias",
            "card": "Ensayar en calma el vuelo, la carretera o la altura.",
            "title": "Autohipnosis para los miedos y las fobias | Onira",
            "desc": "Hipnosis guiada para el miedo a volar, a conducir o a las alturas, escrita en "
                    "tu móvil a partir de la situación que afrontas. Gratis, incluso sin conexión.",
            "h1": "Autohipnosis para los miedos y las fobias",
            "lede": "Una sesión construida alrededor de una situación concreta — el vuelo, el "
                    "ascensor, la autopista — ensayada lo bastante despacio como para que el "
                    "cuerpo deje de tratarla como una emergencia.",
            "why_title": "Por qué la hipnosis ayuda con un miedo concreto",
            "why": [
                "Un miedo no se razona. La reacción llega antes que el razonamiento: el pecho se "
                "cierra, la atención se estrecha y todo ha terminado antes de que un pensamiento "
                "sensato tenga su turno. La hipnosis guiada trabaja sobre lo que se mueve primero "
                "— un ritmo lento y una respiración pausada sacan del estado de alerta, y un "
                "cuerpo fuera de alerta no responde igual al mismo detonante.",
                "Después, la sesión ensaya la escena en lugar de evitarla. Pasas la puerta de "
                "embarque, la rotonda, el ascensor de cristal, a una velocidad en la que sigues "
                "en calma. Ese ensayo repetido es lo que vuelve familiar la situación real, en "
                "lugar de repentina.",
            ],
            "works_on": [
                "La subida física — respiración, pecho, manos — frenada a propósito antes de la escena.",
                "La evitación misma: la situación encoge cada vez que se atraviesa con calma en el ensayo.",
                "Un ancla para el momento: una respiración, una palabra, un gesto que devuelve el estado.",
                "Tu propia situación, si la escribes: un vuelo el mes que viene, un examen, un túnel.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos. Estás consciente en todo momento "
                      "y la sesión termina siempre devolviéndote a la vigilia, así que sirve la "
                      "misma mañana del vuelo, no solo la víspera. Con auriculares y en un sitio "
                      "donde nadie te interrumpa.",
            "faq": [
                ("¿La autohipnosis cura una fobia?",
                 "No. La relajación guiada y el ensayo mental son una herramienta de autoayuda, "
                 "útil para un miedo cotidiano. Una fobia que limita tu vida la trata un "
                 "profesional, a menudo con muy buenos resultados: ahí es donde hay que ir."),
                ("¿Puedo escucharla durante el vuelo?",
                 "Sí, y mucha gente lo hace. La sesión termina devolviéndote a la vigilia, así que "
                 "vale antes y durante — pero nunca conduciendo, ni siquiera una sesión sobre "
                 "conducir."),
                ("¿Tengo que describir lo que me da miedo?",
                 "No, basta con el tema. Si lo describes, el ensayo se vuelve más preciso — y se "
                 "puede quedar en tu móvil, porque el modelo puede funcionar en local."),
            ],
        },
        "letting_go": {
            "slug": "olvidar-a-alguien",
            "nav": "Pasar página",
            "card": "Dejar de repetir la misma conversación en bucle.",
            "title": "Autohipnosis para olvidar a alguien | Onira",
            "desc": "Hipnosis guiada para pasar página tras una ruptura, escrita en tu móvil a "
                    "partir de lo que se te repite en la cabeza. Gratis, incluso sin conexión.",
            "h1": "Autohipnosis para pasar página",
            "lede": "Una sesión para cuando la persona ya se ha ido pero tu cabeza sigue "
                    "manteniendo la conversación.",
            "why_title": "Por qué la hipnosis ayuda a pasar página",
            "why": [
                "Lo que desgasta después de una ruptura no es el recuerdo: es la repetición. Vuelve "
                "la misma escena, la misma frase, la respuesta que deberías haber dado. Cada "
                "pasada reabre el asunto en lugar de cerrarlo, y decidir dejar de pensar en ello "
                "es pensar en ello otra vez.",
                "Una sesión guiada no intenta borrar a nadie — no se puede, y no es el objetivo. "
                "Reduce la carga que lleva pegada el recuerdo: en un estado de calma, la escena se "
                "revisita a distancia y más despacio, hasta que deja de disparar la misma "
                "reacción. El recuerdo se queda; el aguijón se gasta.",
            ],
            "works_on": [
                "La rumiación nocturna, cuando la conversación se reanuda en cuanto llega el silencio.",
                "Las ganas de mirar su perfil, tratadas como un hábito y no como una debilidad.",
                "Devolver la atención a ti: lo que quieres, al margen de esa persona.",
                "Una escena concreta, si la escribes: el último mensaje, un lugar, una fecha que vuelve.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote a la "
                      "vigilia. Las primeras a veces remueven un poco: es normal cuando el tema es "
                      "reciente. Si una sesión te sienta bien, guárdala y repite la misma — aquí "
                      "la repetición hace la mayor parte del trabajo.",
            "faq": [
                ("¿Voy a olvidar a esa persona?",
                 "No, y sería una mala promesa. Lo que cambia es la intensidad: el recuerdo vuelve "
                 "menos veces y pesa menos. Es lo que hace el tiempo, algo más dirigido."),
                ("¿Y si es un duelo y no una ruptura?",
                 "Las sesiones pueden calmar las noches difíciles, pero un duelo no es algo que "
                 "resuelva una aplicación. El acompañamiento humano importa más, y Onira no está "
                 "escrita para eso."),
                ("¿Hace falta escribir su nombre?",
                 "No hace falta, basta con el tema. Con la generación en local, lo que escribas no "
                 "sale nunca del móvil; con Onira Cloud, solo si aceptas, no se guarda nada."),
            ],
        },
        "learning": {
            "slug": "memoria-y-aprendizaje",
            "nav": "Memoria",
            "card": "Entrar en el estado en el que estudiar de verdad cuaja.",
            "title": "Autohipnosis para la memoria y el estudio | Onira",
            "desc": "Hipnosis guiada para estudiar, memorizar y aprender idiomas, escrita en tu "
                    "móvil a partir de lo que estás aprendiendo. Gratis, incluso sin conexión.",
            "h1": "Autohipnosis para la memoria y el aprendizaje",
            "lede": "Una sesión para el estado que el aprendizaje necesita — atención sin prisa y "
                    "sin ruido — escrita alrededor del examen, el idioma o el material que tienes "
                    "delante.",
            "why_title": "Por qué la hipnosis ayuda a estudiar",
            "why": [
                "La mayoría de los problemas de estudio no son problemas de memoria, sino de "
                "estado: media atención está en la fecha de entrega, en el móvil o en lo mal que "
                "va la cosa. Lo que se graba en ese estado es fino, y por eso una hora de repaso "
                "angustiado deja casi nada.",
                "Una sesión guiada baja primero el ruido y coloca el material en el silencio que "
                "queda. El recuerdo se ensaya tal como hará falta — la palabra que llega en una "
                "conversación, la respuesta que llega en el examen — de modo que la práctica se "
                "parezca al momento real.",
            ],
            "works_on": [
                "La inquietud que convierte una sesión de estudio en diez minutos de pantalla.",
                "La recuperación el día del examen: ensayar el recordar, no solo releer.",
                "Aprender idiomas — oírte hablarlo sin la vergüenza que suele frenar.",
                "Una materia concreta, si la escribes: una fecha de examen, una lista de vocabulario.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote a la "
                      "vigilia: están pensadas para usarse antes de estudiar, no en lugar de "
                      "estudiar. Una sesión guardada se puede repetir antes de cada bloque de repaso.",
            "faq": [
                ("¿Sirve para aprender mientras duermo?",
                 "No. Aprender dormido no es algo que la hipnosis consiga, y Onira no lo promete. "
                 "Lo que una sesión sí hace es dejarte en un estado donde el estudio deliberado "
                 "cunde más — estudiar hay que estudiar igual."),
                ("¿Puede ayudarme a recordar algo olvidado?",
                 "Con el recuerdo cotidiano sí — un nombre, una lista, dónde quedó algo. La "
                 "hipnosis no es una forma fiable de recuperar recuerdos lejanos o dolorosos, y "
                 "Onira no está escrita para eso."),
                ("¿Sirve para aprender inglés?",
                 "Sobre todo para la parte de confianza. Las sesiones ensayan hablar sin frenarse, "
                 "que es lo que suele bloquear un idioma que ya conoces a medias."),
            ],
        },
        "pain": {
            "slug": "dolor",
            "nav": "Dolor",
            "card": "Aflojar la tensión y el temor que hacen el dolor más ruidoso.",
            "title": "Autohipnosis y dolor — escrita para ti | Onira",
            "desc": "Autohipnosis guiada junto a tu tratamiento: menos tensión, menos temor a la "
                    "próxima crisis, noches más llevaderas. Una herramienta de alivio, no una cura.",
            "h1": "Autohipnosis para convivir con el dolor",
            "lede": "Una sesión para lo que en el dolor no es la lesión: la tensión con que te "
                    "proteges, el temor a la próxima crisis y las noches que te quita.",
            "why_title": "Qué puede y qué no puede hacer la hipnosis con el dolor",
            "why": [
                "El dolor nunca es solo una señal del cuerpo. Cuánta atención ocupa, con cuánta tensión "
                "te proteges a su alrededor, cuánto temes el próximo episodio: todo eso cambia su "
                "intensidad vivida. Son esas partes las que una sesión guiada puede alcanzar, y suelen "
                "marcar la diferencia entre un día difícil y un día imposible.",
                "Lo que no hace es eliminar la causa. Este tema está escrito como acompañamiento de tu "
                "tratamiento, nunca como sustituto, y no es motivo para saltarte una cita ni cambiar lo "
                "que te han recetado. Un dolor nuevo, que empeora o sin explicación es primero cosa de "
                "un médico.",
            ],
            "works_on": [
                "La protección refleja y la tensión muscular que se acumulan alrededor de una zona dolorida.",
                "Conciliar el sueño cuando el dolor devuelve la atención una y otra vez.",
                "La anticipación de la próxima crisis, que lo tensa todo antes de que llegue.",
                "El lugar del dolor en el día: en el borde de la atención en vez de en el centro.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote al estado de "
                      "alerta. Lo que la gente describe suele ser parcial y temporal — bajar el volumen, "
                      "no apagarlo — y llega con la repetición, no de una vez.",
            "faq": [
                ("¿La hipnosis puede curar mi dolor?",
                 "No, y lo que afirme lo contrario te está vendiendo algo. La relajación y la sugestión "
                 "se usan habitualmente junto a la atención médica para hacer el dolor más llevadero. "
                 "Onira es una herramienta de relajación en ese sentido: un complemento, no un "
                 "tratamiento."),
                ("¿Lo seguiré sintiendo?",
                 "Lo más probable es que sí. El objetivo realista es que ocupe menos: menos tensión "
                 "alrededor, menos temor antes, más sitio para el resto del día."),
                ("¿Es compatible con mi medicación?",
                 "Una sesión no interactúa con nada de lo que tomas. Lo importante es que nunca "
                 "reduzcas ni dejes un tratamiento recetado porque una sesión te alivió: esa decisión "
                 "es de quien te lo recetó."),
                ("¿Y para la migraña?",
                 "La tensión y la anticipación alrededor de la crisis sí son alcanzables; la crisis en "
                 "sí es un fenómeno neurológico y un asunto médico. No uses una sesión en lugar de un "
                 "tratamiento que te funciona."),
            ],
        },
        "ibs": {
            "slug": "intestino-irritable",
            "nav": "Intestino irritable",
            "card": "Calmar el bucle intestino-cerebro que mantiene los brotes.",
            "title": "Autohipnosis y síndrome de intestino irritable | Onira",
            "desc": "Autohipnosis guiada para la parte de estrés del SII: vientre más calmado, menos "
                    "anticipación, días más llevaderos. Un complemento, no un tratamiento.",
            "h1": "Autohipnosis y síndrome de intestino irritable",
            "lede": "Una sesión para el bucle en el que el estrés agrava los síntomas y los síntomas "
                    "alimentan el estrés — la parte del SII que responde a la calma.",
            "why_title": "Por qué la relajación llega al intestino",
            "why": [
                "El intestino y el sistema nervioso hablan sin parar. Por eso una semana tensa se nota "
                "en la digestión, y por eso el miedo a un brote en el peor momento basta a veces para "
                "provocarlo. La relajación guiada actúa justo sobre ese eje: baja el estado de alerta "
                "que mantiene el bucle en marcha.",
                "Conviene ser preciso, porque la distinción importa: la hipnoterapia dirigida al "
                "intestino es una opción reconocida en el manejo del SII, recomendada por las guías "
                "clínicas cuando otros enfoques no han bastado — pero es un programa estructurado "
                "impartido por un terapeuta formado. Onira no es ese programa. Es una herramienta de "
                "relajación que trabaja sobre el mismo eje del estrés, al lado de tu seguimiento y no "
                "en su lugar.",
            ],
            "works_on": [
                "La anticipación: organizar el día según dónde están los baños, y lo que eso cuesta.",
                "La tensión abdominal y la respiración contenida durante un brote.",
                "El sueño, que sufre en ambos sentidos cuando los síntomas están activos.",
                "Una situación concreta, si la escribes: un viaje largo, un restaurante, un día en la oficina.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos. Los síntomas digestivos cambian "
                      "despacio: júzgalo por varias semanas de uso regular, no por una sesión.",
            "faq": [
                ("¿Es lo mismo que la hipnoterapia dirigida al intestino?",
                 "No. Esa es un programa estructurado con un terapeuta formado, normalmente varias "
                 "sesiones a lo largo de dos o tres meses. Onira escribe sesiones de relajación a "
                 "partir de lo que le cuentas. Si quieres el protocolo clínico, pide a tu médico que "
                 "te derive."),
                ("¿Hace falta un diagnóstico primero?",
                 "Sí. Los síntomas digestivos tienen muchas causas y algunas hay que estudiarlas: "
                 "sangrado, pérdida de peso sin explicación o un cambio duradero en tu ritmo habitual "
                 "son cosa de un médico, no de una aplicación."),
                ("¿Puedo usarla durante un brote?",
                 "Sí, y mucha gente lo hace. Ponte donde nadie te interrumpa y tómalo como aflojar la "
                 "tensión alrededor del episodio, no como detenerlo."),
            ],
        },
        "emotional_recovery": {
            "slug": "calma-emocional",
            "nav": "Calma emocional",
            "card": "Reposar después de algo duro, sin volver a vivirlo.",
            "title": "Autohipnosis y calma emocional | Onira",
            "desc": "Autohipnosis guiada para después del golpe: noches más tranquilas, menos rumiación, "
                    "días más estables. Una herramienta de relajación, no terapia de trauma.",
            "h1": "Autohipnosis para la calma emocional",
            "lede": "Una sesión para el después: cuando lo duro ya pasó pero el sueño, los nervios y la "
                    "atención todavía no lo han alcanzado.",
            "why_title": "Calmar el después, sin reabrirlo",
            "why": [
                "Después de algo difícil, el cuerpo suele quedarse en tensión mucho después del "
                "acontecimiento. Se nota en un sueño roto, en la irritabilidad, en pensamientos que "
                "vuelven en bucle por la noche, en sobresaltos que no se apagan. Son réplicas "
                "corrientes, y responden bien a una calma deliberada.",
                "Estas sesiones están escritas para calmar ese estado, no para volver a lo que lo "
                "causó. No te pedirán revisitar un recuerdo ni contar lo que pasó. Ese trabajo existe, "
                "ayuda, y se hace con un profesional formado que puede acompañarte mientras dura — no "
                "a solas con un teléfono.",
            ],
            "works_on": [
                "Un sueño que se rompió tras una época difícil y no ha vuelto.",
                "La rumiación nocturna: la misma escena repitiéndose sin resolverse.",
                "Un cuerpo en alerta: pecho apretado, mandíbula tensa, sobresaltos por nada.",
                "Atravesar días normales mientras algo pesado todavía se asienta.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan siempre con una vuelta "
                      "completa al estado de alerta. Si una sesión te deja con más angustia en vez de "
                      "más calma, deja de usarla y háblalo con alguien cualificado.",
            "faq": [
                ("¿Esto trata el trauma o el estrés postraumático?",
                 "No, y no está escrito para intentarlo. Las reviviscencias, las pesadillas, la "
                 "disociación o una evitación que organiza tu vida tienen tratamiento — con un "
                 "clínico formado en trauma. Onira es una herramienta de relajación para el después, "
                 "para usar junto a esa ayuda si la tienes."),
                ("¿Una sesión me hará recordar cosas?",
                 "No es su diseño, y no te invitará a ir a buscarlas. La hipnosis tampoco es una forma "
                 "fiable de recuperar recuerdos — un resultado bien establecido, y una de las razones "
                 "por las que este tema se queda en calmar el presente en vez de hurgar en el pasado."),
                ("¿Y si me siento peor durante una sesión?",
                 "Párala, abre los ojos, vuelve a la habitación. Esa reacción es una señal de que "
                 "conviene trabajar con una persona y no con una aplicación, y merece tomarse en "
                 "serio en vez de forzarla."),
                ("¿El duelo es lo mismo?",
                 "Lo bastante parecido como para que el tema sirva. Las sesiones pueden estabilizar los "
                 "días y las noches; no acortarán un duelo, y no es su función."),
            ],
        },
        "mental_reset": {
            "slug": "reprogramar-la-mente",
            "nav": "Reprogramar la mente",
            "card": "Calmar la mente y ensayar otra forma de reaccionar.",
            "title": "Autohipnosis para reprogramar tu mente | Onira",
            "desc": "Autohipnosis guiada para calmar la mente y ensayar respuestas nuevas ante lo que "
                    "siempre te dispara. Escrita para ti, privada, incluso sin conexión.",
            "h1": "Autohipnosis para reprogramar tu mente",
            "lede": "Una sesión para lo que se repite solo: la reacción automática, el pensamiento de "
                    "siempre, el bucle que ya conoces de memoria.",
            "why_title": "Qué significa de verdad \"reprogramar\"",
            "why": [
                "La palabra sugiere abrir la cabeza y cambiar una línea de código. No funciona así, y "
                "vale la pena decirlo: lo que cambia con la repetición no es un programa sino una "
                "costumbre mental — la respuesta que aparece primero, antes de que decidas nada.",
                "Ahí es donde una sesión guiada tiene sentido. Primero baja el ruido, porque una mente "
                "acelerada no ensaya nada; después te hace recorrer la escena de siempre con otra "
                "reacción, con calma y en detalle. Ensayada varias veces, esa versión empieza a llegar "
                "antes que la automática. Es lento y es repetición, no un interruptor.",
            ],
            "works_on": [
                "Calmar una mente que no para — el paso previo, sin el cual lo demás no sirve.",
                "La reacción automática ante algo concreto: una crítica, un atasco, un mensaje que no llega.",
                "El diálogo interno que ya sabes de memoria, ensayado en una versión más justa.",
                "Una escena que puedes nombrar: una reunión, una conversación pendiente, una rutina que quieres cambiar.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote al estado de "
                      "alerta. Lo que se nota primero es la calma; el cambio de reacción llega con "
                      "semanas de repetición, no con una sesión.",
            "faq": [
                ("¿De verdad se puede reprogramar la mente?",
                 "No como un ordenador, y desconfía de quien lo prometa. Lo que sí se puede es ensayar "
                 "una respuesta distinta hasta que aparezca sola, que es como cambia cualquier "
                 "costumbre. Onira está escrita para ese ensayo, no para un borrado y reinstalación."),
                ("¿En cuánto tiempo se nota?",
                 "La parte de calma, casi enseguida. La parte de reacción, con repetición regular — "
                 "piensa en semanas de uso frecuente y en una escena concreta cada vez, no en un "
                 "propósito general."),
                ("¿Es lo mismo que las afirmaciones?",
                 "Se parecen en la superficie y se diferencian en el estado. Repetir una frase con la "
                 "cabeza acelerada rebota; la sesión primero baja ese ruido y luego trabaja la escena "
                 "entera, no una frase suelta."),
                ("¿Sirve para calmar la mente antes de dormir?",
                 "Sí, aunque la sesión termina devolviéndote al estado de alerta. Si lo que buscas es "
                 "dormirte, el tema de sueño está escrito justo para eso."),
            ],
        },
        "anger": {
            "slug": "controlar-la-ira",
            "nav": "Ira",
            "card": "Bajar el calor antes de reaccionar.",
            "title": "Autohipnosis para controlar la ira | Onira",
            "desc": "Autohipnosis guiada para calmar la ira y la irritabilidad: relajar primero el "
                    "cuerpo y ensayar una reacción más lenta. Privada, gratuita, incluso sin conexión.",
            "h1": "Autohipnosis para controlar la ira",
            "lede": "Una sesión para los segundos antes de estallar: el calor, la mandíbula apretada, "
                    "la frase de la que te arrepentirás. Escrita en torno a lo que te saca de quicio.",
            "why_title": "Por qué ensayar en calma ayuda con la ira",
            "why": [
                "La ira no empieza cuando gritas. El cuerpo ya está tenso, la mandíbula apretada y la "
                "respiración corta, y cuando te das cuenta la reacción ya va en marcha. Es el peor "
                "momento para intentar razonar.",
                "Una sesión guiada actúa antes. Primero baja la tensión de fondo, porque un cuerpo "
                "tranquilo le deja menos que alimentar, y luego te lleva por tu detonante habitual con "
                "una respuesta más lenta. Ensayada en reposo, esa respuesta acaba llegando antes que la "
                "automática.",
            ],
            "works_on": [
                "Bajar la tensión de fondo que hace grandes las cosas pequeñas.",
                "Las primeras señales en el cuerpo (calor, mandíbula, hombros), lo único sobre lo que aún puedes actuar.",
                "Un detonante concreto si lo escribes: el tráfico, un compañero, un hijo, un mensaje.",
                "La pausa en sí, ensayada hasta que sale sin esfuerzo.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote al estado de "
                      "alerta. La calma se nota enseguida; un cambio de reacción llega con semanas de "
                      "repetición, no con una sesión.",
            "faq": [
                ("¿Puede la autohipnosis curar la ira?",
                 "No. Es una herramienta de relajación que ayuda a detectar la subida. Si la ira te "
                 "lleva a hacer daño a alguien o a ti, o se te escapa de las manos, habla con un "
                 "profesional: Onira no es un tratamiento."),
                ("¿Puedo usarla para mi pareja o mi hijo?",
                 "Una sesión es para quien la escucha y solo funciona si esa persona la elige. No es "
                 "una forma de cambiar a otro."),
                ("¿Cuánto tarda en notarse?",
                 "Casi todos se sienten más tranquilos desde la primera sesión. Reaccionar distinto en "
                 "el momento necesita repetición: cuenta con unas semanas."),
            ],
        },
        "burnout": {
            "slug": "burnout",
            "nav": "Agotamiento",
            "card": "Recuperar algo de terreno cuando el trabajo te ha vaciado.",
            "title": "Hipnosis para el burnout: autohipnosis guiada | Onira",
            "desc": "Hipnosis para el burnout: autohipnosis guiada para descansar de verdad, desconectar "
                    "del trabajo y dormir. Una ayuda para relajarse, no un tratamiento.",
            "h1": "Hipnosis para el burnout y el agotamiento",
            "lede": "Una sesión para cuando descansar ya no descansa: las tardes cansadas pero "
                    "tensas, el trabajo que te sigue a casa, el sueño que no repara nada.",
            "why_title": "Qué puede y qué no puede hacer una sesión por el burnout",
            "why": [
                "El burnout no se arregla con una técnica. Viene de una carga, y es la carga lo que "
                "hay que cambiar. Lo que una sesión guiada puede darte es un rato fiable cada día en "
                "el que no se te pide nada, más difícil de lo que parece cuando la mente repasa la "
                "lista de tareas.",
                "Está escrita como acompañamiento del resto de tu recuperación, nunca como sustituto. "
                "Si no puedes funcionar, llevas semanas sin dormir o te sientes sin esperanza, eso "
                "es primero para un médico.",
            ],
            "works_on": [
                "Desconectar del trabajo al final del día en vez de llevarlo a la cama.",
                "Dormirte cuando la mente repasa el día.",
                "Dejar que el cuerpo salga de su alerta permanente.",
                "Unos minutos protegidos en los que no hay nada que decidir.",
            ],
            "expect": "Las sesiones duran entre 15 y 30 minutos, y una corta cabe en una pausa del "
                      "trabajo. Lo que se describe es sentirse más descansado un rato, y se acumula con "
                      "el uso diario. No sustituye las vacaciones ni una conversación sobre la carga.",
            "faq": [
                ("¿Puede la hipnosis curar el burnout?",
                 "No. Puede ayudarte a descansar y dormir mejor mientras te ocupas de las causas. "
                 "Onira es una herramienta de relajación, no un tratamiento."),
                ("¿Es lo mismo que la hipnoterapia?",
                 "No. La hipnoterapia la hace un profesional, en consulta, con un seguimiento. Onira es "
                 "autohipnosis guiada en casa: puede acompañar una terapia o servir para descansar entre "
                 "sesiones, pero no la sustituye."),
                ("¿Cuándo debo ir al médico?",
                 "Si el agotamiento dura semanas, no puedes trabajar ni cuidarte, o baja el ánimo, "
                 "consulta a un médico o a un psicólogo. No esperes a que una sesión lo arregle."),
                ("¿Puedo usarla durante la jornada?",
                 "Sí, en un sitio tranquilo. No mientras conduces ni en nada que exija atención."),
            ],
        },
        "night_waking": {
            "slug": "despertares-nocturnos",
            "nav": "Despertares nocturnos",
            "card": "Volver a dormirte tras despertar a las tres de la madrugada.",
            "title": "Autohipnosis para los despertares nocturnos | Onira",
            "desc": "Una sesión guiada para despertar de madrugada y no volver a dormirte: bajar la "
                    "alerta, olvidar el reloj y dormirte otra vez. Privada, incluso sin conexión.",
            "h1": "Autohipnosis para los despertares nocturnos",
            "lede": "Una sesión para el despertar de las tres: el pensamiento que da vueltas, el reloj "
                    "que no puedes dejar de mirar, el miedo a la mañana.",
            "why_title": "Por qué lo difícil es volver a dormirse",
            "why": [
                "Despertarse un momento por la noche es normal. Lo que te mantiene despierto es lo "
                "que viene después: mirar la hora, contar las horas que quedan, estar un poco más "
                "alerta con cada cuenta. El esfuerzo por dormir es justo lo que despierta.",
                "Una sesión pensada para mitad de la noche es lenta y baja a propósito. Da a tu "
                "atención un sitio suave donde descansar, quita la presión de dormir y no te pide "
                "nada.",
            ],
            "works_on": [
                "Soltar el reloj y la aritmética del sueño que queda.",
                "Calmar el pensamiento que provocó el despertar.",
                "Relajar el cuerpo sin pedirle que lo intente.",
                "Volver a dormirte sin que te traigan de vuelta a la alerta al final.",
            ],
            "expect": "Mantén el volumen bajo y el teléfono boca abajo. Las sesiones se escuchan hasta "
                      "el final o hasta que te duermes. Varias semanas con la misma rutina pesan más "
                      "que una sola noche.",
            "faq": [
                ("¿Puedo dormirme durante la sesión?",
                 "Es la idea. Una sesión de sueño está escrita para que te dejes ir, y no se pierde "
                 "nada si ocurre. Para hacerlo sin la app, aquí tienes [el método para dormirte con "
                 "autohipnosis](/es/guias/dormirse-con-autohipnosis/)."),
                ("¿Y si me despierto a la misma hora cada noche?",
                 "Un patrón regular conviene comentarlo con un médico, sobre todo si hay ronquidos "
                 "fuertes, dolor o cansancio durante el día. Una sesión puede suavizar el despertar, "
                 "no diagnosticarlo."),
                ("¿Debo mirar el teléfono a las tres de la madrugada?",
                 "Baja el brillo, inicia la sesión y deja el teléfono boca abajo. Evita todo lo demás."),
            ],
        },
    },
}

# ----------------------------------------------------------------- guides ----

# Question pages, as opposed to the theme pages above. A theme page answers
# "I want a session about X"; a guide answers a question someone types before
# they know an app is the answer — which is where the traffic that has never
# heard of Onira comes from. Each one ends on the app as the concrete answer
# rather than opening with it.
#
# Same contract as THEMES: the keys are matched across languages to build the
# hreflang set, the slugs are not, and a guide only has to exist where the
# question is actually asked. The order here is the order of the nav cards and
# the sitemap.
GUIDES = ["fall_asleep", "vs_meditation", "does_it_work", "street_hypnosis",
          "is_it_safe", "learn_self_hypnosis"]

EN["guide_dir"] = "guides"
EN["ui"]["guides_title"] = "Questions people ask"
EN["ui"]["guides_crumb"] = "Guides"
EN["ui"]["guide_answer_title"] = "The short answer"
EN["ui"]["guide_cta_title"] = "Try it tonight"
EN["guides"] = {
    "fall_asleep": {
        "slug": "how-to-fall-asleep-with-self-hypnosis",
        "nav": "Falling asleep",
        "card": "The method, step by step, for the nights your mind will not stop.",
        "title": "How to Fall Asleep With Self-Hypnosis | Onira",
        "desc": "A step-by-step self-hypnosis method for falling asleep when your mind "
                "will not stop, and what to do when it does not work the first time.",
        "h1": "How to fall asleep with self-hypnosis",
        "lede": "A practical method for the nights when the body is tired and the mind "
                "is still running — and an honest account of what it can and cannot do.",
        "answer": "Lie down, let your eyes close, and count slowly down from twenty, "
                  "letting each number land on an out-breath. At every number, release one "
                  "specific place — jaw, shoulders, hands. When you reach one, picture a "
                  "single quiet scene in as much sensory detail as you can hold, and stay "
                  "in it. The point is not to force sleep; it is to give the mind one slow "
                  "thing to do instead of the fast ones it had planned.",
        "sections": [
            ("Why counting yourself down works",
             ["Insomnia at the start of the night is rarely a lack of tiredness. It is a "
              "mind that has been given nothing to do and has filled the gap with tomorrow. "
              "Self-hypnosis works on that gap directly: a slow, repetitive, mildly "
              "demanding task occupies exactly the attention that would otherwise rehearse "
              "an argument or a deadline.",
              "The descending count matters more than the number. Counting down implies "
              "arrival, and pairing each number with an out-breath slows the breath without "
              "you having to think about breathing — which is the reliable way to shift the "
              "nervous system out of its alert setting."],
             []),
            ("The method, step by step",
             ["None of this needs training, and none of it needs you to believe in anything. "
              "It needs about fifteen minutes and a willingness to start over when you drift "
              "into thinking, which you will."],
             ["Set the room up first: dark, cool, phone face down. Deciding to check "
              "something halfway through is what ends most attempts.",
              "Lie on your back, arms at your sides, and take three breaths that are longer "
              "on the way out than on the way in.",
              "Count down from twenty. Say each number silently as you breathe out.",
              "With each number, release one place: jaw, tongue, shoulders, hands, stomach, "
              "thighs, feet. Naming the place is what makes it let go.",
              "At one, choose a scene — a beach at dusk, a path through trees, a room you "
              "remember — and fill it in: the temperature, the sound, what is underfoot.",
              "When you notice you have wandered off into thinking, do not start again from "
              "twenty. Pick the count back up wherever you left it and carry on."]),
            ("What to do when it does not work",
             ["The first few attempts often end in a wandering mind, and that is not failure "
              "— it is the ordinary way attention behaves before it settles into a habit. "
              "What changes the outcome is repetition at the same time of night, so the "
              "sequence itself becomes a cue.",
              "If you are still awake after twenty minutes or so, get up, keep the lights "
              "low, and do something dull until you feel sleepy. Lying in bed fighting for "
              "sleep teaches the body that bed is a place where you fight for sleep, which "
              "is the one association worth protecting against."],
             []),
            ("Where a written session helps",
             ["Doing this from memory means part of you is running the instructions, which "
              "is part of you staying awake. Being narrated to removes that job: you follow "
              "a voice instead of remembering a list, which is why guided sessions work "
              "better than self-directed ones for most people at bedtime.",
              "Onira writes the session on your phone around what is actually keeping you "
              "up — if you type that you cannot stop replaying a conversation, the imagery "
              "and suggestions are built on that rather than on a generic beach. It runs "
              "the model on the device, so nothing you type is uploaded, and it works with "
              "the phone offline and face down (Onira Cloud is there if you prefer)."],
             []),
        ],
        "faq": [
            ("How long does it take to fall asleep this way?",
             "Most people who get on with it fall asleep somewhere in the scene rather than "
             "at the end of the count — often fifteen to twenty-five minutes in. If you are "
             "regularly still awake at the end, treat it as a signal to look at the hours "
             "before bed rather than to try harder in bed."),
            ("Is self-hypnosis safe to do at night?",
             "For ordinary sleeplessness, yes — it is guided relaxation, and the worst "
             "common outcome is that you stay awake. It is not a treatment for a sleep "
             "disorder, and persistent insomnia, sleep apnoea or insomnia alongside low "
             "mood are matters for a doctor."),
            ("Can I use a recording instead of doing it myself?",
             "Yes, and for falling asleep a recording is usually better: it removes the job "
             "of remembering the steps. What a recording cannot do is mention the thing you "
             "are actually turning over, which is the gap a session written in the moment "
             "fills."),
            ("Can hypnotherapy help me get to sleep?",
             "Hypnotherapy has a modest but genuine record for sleep onset, which is why a self-hypnosis session is a reasonable thing to try on a night your mind will not stop. It is a relaxation tool rather than treatment: if sleeplessness lasts weeks, see a doctor as well as using it."),
        ],
    },
    "vs_meditation": {
        "slug": "hypnosis-vs-meditation",
        "nav": "Hypnosis vs meditation",
        "card": "Two states, two aims — and which one fits what you want tonight.",
        "title": "Hypnosis vs Meditation: Difference and Which to Use | Onira",
        "desc": "What actually separates guided hypnosis from meditation, what each one is "
                "good at, and how to pick between them for sleep, anxiety or a habit.",
        "h1": "Hypnosis vs meditation",
        "lede": "They look similar from the outside — eyes closed, slow breathing, a calm "
                "voice — and they are aimed at two different things.",
        "answer": "Meditation trains attention: you practise noticing where the mind went "
                  "and bringing it back, without trying to change what you find. Hypnosis "
                  "uses a relaxed, focused state to rehearse something specific — sleeping, "
                  "staying steady in a meeting, not reaching for the cigarette. If you want "
                  "a general skill, meditate. If you want to work on one named thing, a "
                  "hypnosis session is the more direct tool.",
        "sections": [
            ("What is actually different",
             ["Both practices produce a similar physiological state: slower breath, lower "
              "arousal, narrowed attention. The difference is what you do once you are "
              "there. A meditation keeps returning you to a neutral anchor and asks nothing "
              "of the content of your mind. A hypnosis session takes that same settled "
              "state and puts suggestion into it — images, phrases and rehearsals aimed at "
              "one outcome.",
              "That is also why hypnosis is structured and meditation often is not. A "
              "session has an arc: an induction that settles you, a deepening, imagery, the "
              "suggestions themselves, an anchor to carry out, and a deliberate return to "
              "full alertness. Each part exists to make the next one land."],
             []),
            ("What each one is good at",
             ["Neither is a better practice in the abstract. They answer different "
              "questions, and the honest way to choose is by what you want in the next "
              "month rather than by which sounds more serious."],
             ["Meditation, for a general relationship with your own attention: less "
              "reactivity, more room between a feeling and what you do about it. It pays "
              "off slowly and broadly.",
              "Hypnosis, for a specific target: falling asleep, a fear of flying next "
              "Tuesday, the first ten minutes of a task you keep avoiding, a habit you want "
              "interrupted.",
              "Meditation asks you to stop chasing an outcome, which is exactly what makes "
              "it frustrating when you have one.",
              "Hypnosis is outcome-shaped, which makes it easier to start with and easier "
              "to over-claim for — no session rewrites a life in one sitting."]),
            ("Is one of them better evidenced?",
             ["Both have a real literature and both have more enthusiasm than evidence "
              "around the edges. Mindfulness-based programmes have the larger body of "
              "clinical work, mostly around stress, relapse in depression and chronic pain. "
              "Clinical hypnotherapy has a narrower but genuine record — pain and procedural "
              "distress are its strongest showing, with useful results for sleep onset and "
              "irritable bowel symptoms.",
              "What neither has is a claim to replace treatment. Both are adjuncts: things "
              "that help alongside care, not instead of it."],
             []),
            ("You do not have to pick one",
             ["A common and sensible pattern is meditation as the daily practice and a "
              "hypnosis session for the specific thing that is in the way this week. They "
              "do not compete; if anything, regular meditation makes the settling stage of a "
              "session faster.",
              "Onira sits on the hypnosis side of this. You pick the target, add a sentence "
              "about what is actually going on, and a model, on the phone or on Onira Cloud, "
              "writes a session around it, then narrates it — no account, and nothing "
              "generic about the imagery."],
             []),
        ],
        "faq": [
            ("Can hypnosis make me do something I do not want to do?",
             "No. In a self-hypnosis session you stay aware and in control throughout, and "
             "suggestions that cut against what you actually want simply do not take. "
             "Stage and [street hypnosis](/guides/how-street-hypnosis-works/) are entertainment "
             "built on volunteers who are willing to play along, and not what a therapeutic "
             "session is."),
            ("Which is better for anxiety?",
             "For anxiety as a general pattern, meditation has the better long-run "
             "evidence. For a specific anxious situation you can name — a flight, a "
             "presentation, a scan — rehearsing it in a hypnosis session tends to be more "
             "useful than sitting with the breath."),
            ("Is guided meditation the same as hypnosis?",
             "It is the nearest thing. A guided meditation that visualises an outcome and "
             "repeats suggestions is doing most of what a hypnosis session does; the label "
             "differs more than the practice."),
            ("What is the difference between hypnosis and meditation?",
             "Meditation trains attention in general and does not try to change what it finds; hypnosis uses the same calm, focused state to rehearse one specific target, such as sleep or a habit. The physiology is similar, the intent is not. For a broad skill, meditate; for one named thing, hypnosis is more direct."),
        ],
    },
    "does_it_work": {
        "slug": "does-self-hypnosis-work",
        "nav": "Does it work?",
        "card": "What the evidence supports, what it does not, and who it fails.",
        "title": "Does Self-Hypnosis Actually Work? | Onira",
        "desc": "An honest look at what self-hypnosis is good for, what the evidence "
                "supports, who it does not work for, and how to tell it is doing something.",
        "h1": "Does self-hypnosis actually work?",
        "lede": "Yes, for some things, moderately, and not for everyone — which is a duller "
                "answer than either side of the argument usually gives.",
        "answer": "Self-hypnosis has decent evidence for sleep onset, for pain and "
                  "procedural distress, and for lowering the arousal that feeds anxiety in a "
                  "specific situation. It has weak evidence as a standalone treatment for "
                  "anything clinical, and roughly one person in four responds poorly to "
                  "suggestion regardless of technique. It is a real tool with a narrow "
                  "remit, not a cure and not a placebo.",
        "sections": [
            ("What it is good at",
             ["The clearest results are the least dramatic ones. Getting to sleep faster, "
              "sitting through a dental or medical procedure with less distress, taking the "
              "edge off pain, and going into one identifiable stressful event calmer than "
              "you otherwise would. All of these share a shape: a short horizon and a "
              "physical component that relaxation genuinely moves.",
              "Habit work — smoking, nail biting, the first ten minutes of an avoided task "
              "— sits a step below that. Sessions help, most reliably as one part of a plan "
              "rather than as the plan, and the effect comes from repetition rather than "
              "from any single session being powerful."],
             []),
            ("What it is not",
             ["It is not therapy, and it does not treat depression, an anxiety disorder, "
              "PTSD or an eating disorder. It is not a way to recover forgotten memories — "
              "suggestion makes memory less reliable, not more. It is not a substitute for "
              "medication anyone has prescribed you, and no honest session will suggest "
              "otherwise.",
              "It is also not fast. The marketing around hypnosis leans on single dramatic "
              "sessions, and the actual pattern is a modest effect that accumulates with "
              "daily use over weeks."],
             []),
            ("Why it does not work for everyone",
             ["Suggestibility varies between people and is fairly stable over a lifetime. "
              "Somewhere around one in four people respond weakly to hypnotic suggestion no "
              "matter how it is delivered, and about the same proportion respond strongly. "
              "That is not a matter of intelligence or willpower, and there is no technique "
              "that reliably moves someone from one group to the other.",
              "The practical consequence is worth knowing before you start: if three or "
              "four honest attempts do nothing at all, the reasonable conclusion is that "
              "this is not your tool, rather than that you did it wrong."],
             []),
            ("How to tell whether it is doing anything",
             ["Judge it on the target, not on the experience. People expect to feel "
              "hypnotised and mostly do not — the state is unremarkable from the inside, "
              "closer to being absorbed in a book than to anything theatrical. Feeling "
              "nothing special during a session says very little about whether it worked.",
              "Pick one measurable thing and watch it for two weeks: minutes to fall "
              "asleep, cigarettes in a day, whether you started the task. If the number "
              "moves, keep going; if it does not, stop and try something else. That is a "
              "better test than any account of how deep you went."],
             []),
            ("Where Onira fits",
             ["Onira is a relaxation and self-hypnosis tool, and deliberately not sold as "
              "more than that. What it changes about the usual offering is specificity: "
              "instead of a recording made for everyone, a model on your phone writes the "
              "session around the theme you pick and the sentence you type, then narrates "
              "it aloud.",
              "It can run entirely on the device, so what you type about your own life never "
              "leaves the phone; Onira Cloud is an option only if you agree, and it does not "
              "keep the text. There is no account either way. If "
              "you are in real distress, that is a conversation to have with a person, and "
              "no app is the right answer to it."],
             []),
        ],
        "faq": [
            ("Is self-hypnosis just the placebo effect?",
             "Expectation is a real part of it, as it is in most of medicine. But hypnotic "
             "responding shows up in ways placebo alone does not predict — it varies by "
             "trait suggestibility, and imaging studies find state changes that track it. "
             "The fair summary is a modest genuine effect with an expectation component on "
             "top."),
            ("How often should I do a session?",
             "Daily, for two or three weeks, if you are working on a habit or on sleep. The "
             "effect is cumulative, and the single biggest predictor of getting anything "
             "out of it is having actually done it repeatedly."),
            ("Can I get stuck in hypnosis?",
             "No. Without a voice guiding you, the state simply fades or turns into sleep. "
             "A session that ends properly includes a deliberate return to full alertness "
             "for comfort, not for safety."),
            ("Does self-hypnosis still work if I fall asleep during it?",
             "Yes, and it is usually fine. If the session is for sleep, drifting off is the goal. If it is for something else, the suggestions heard before you dozed still count, though you may take in less of the later ones; if it keeps happening, move the session earlier in the evening or sit up rather than lie down."),
        ],
    },
    "street_hypnosis": {
        "slug": "how-street-hypnosis-works",
        "nav": "Street hypnosis",
        "card": "Real, not mind control — and the same mechanism works on yourself.",
        "title": "How Street Hypnosis Works (And Is It Real?) | Onira",
        "desc": "What is really happening in street hypnosis: the stiff arm, the "
                "handshake, why it works on some people and not others, and "
                "whether it is legal.",
        "h1": "How street hypnosis works",
        "lede": "The stiff arm, the frozen handshake, the volunteer who forgets their own "
                "name — what is going on there, and how much of it is real.",
        "answer": "Street hypnosis is real, and it is not mind control. What the hypnotist "
                  "uses is suggestion, expectation and the volunteer's own willingness to "
                  "go along with the frame — plus a quick screening step that finds the "
                  "people who respond strongly, because roughly one person in four does. "
                  "Nobody is controlled, nobody loses their memory of it, and nobody does "
                  "anything they would genuinely refuse. The same mechanism, minus the "
                  "theatre, is what self-hypnosis uses when you direct it at yourself.",
        "sections": [
            ["What is actually happening",
             ["Hypnosis is focused attention plus suggestion. Narrow someone's attention "
              "hard enough, give them a clear expectation of what is about to happen, and "
              "suggestions start being acted on before the usual critical checking gets "
              "involved. That is the whole mechanism, on a street corner or in a session.",
              "The street version adds two things a recorded session cannot. First, a "
              "person who is socially committed: they stopped, they agreed, people are "
              "watching, and backing out now would be its own small embarrassment. Second, "
              "selection — the hypnotist tries several people and keeps the ones who "
              "respond, which is why the clips you see are all successes."],
             []],
            ["The stiff arm and the frozen handshake",
             ["The set pieces are less mysterious than they look, and each one has a job:"],
             ["**Suggestibility tests** — the stiff arm that will not bend, hands stuck "
              "together, eyelids that will not open. These come first because they tell "
              "the hypnotist how responsive someone is before anything bigger is tried.",
              "**Convincers** — the same tests, doing a second job. Feeling your own arm "
              "refuse to bend is far more persuasive than being told it will, and that "
              "belief makes the next suggestion land harder.",
              "**Pattern interrupt** — the handshake induction. An automatic social action "
              "is started and then broken mid-way, leaving a half-second of blankness, and "
              "a clear instruction is dropped into it. It is surprise used as a doorway, "
              "not a magic word.",
              "**Compliance and rapport** — the unglamorous ingredient. The volunteer wants "
              "this to work. That is not cheating; wanting it is part of how suggestion "
              "works at all."]],
            ["Is it real, or are they actors?",
             ["Mostly real, with the caveat that you are watching an edit. Responsiveness "
              "to hypnotic suggestion varies between people and is fairly stable across a "
              "lifetime: around one in four people respond strongly, about the same "
              "proportion barely respond at all, and the rest sit in between. A street "
              "hypnotist finds the first group and films them.",
              "What is not real is the loss of self. Volunteers stay aware throughout, "
              "remember it afterwards, and can stop whenever they decide to. The dramatic "
              "part — someone unable to recall their name for ten seconds — is a temporary "
              "suggestion someone is going along with, not an off switch."],
             []],
            ["Is hypnosis illegal?",
             ["Doing it is generally legal, and performing it in public is what gets "
              "regulated rather than the thing itself. The United Kingdom is the clearest "
              "example: the Hypnotism Act 1952 requires a licence from the local authority "
              "before hypnotism is performed as public entertainment. Elsewhere the rules "
              "vary by country and sometimes by city, and some places restrict who may use "
              "hypnosis in a clinical context.",
              "The part that matters more than licensing is consent. Hypnotising a stranger "
              "who has not clearly agreed is not a prank, and \"they said yes after I "
              "started\" is not agreement. If you try any of this, ask first, take no for "
              "an answer, and leave anyone who seems distressed alone."],
             []],
            ["What it means if you want to try it on yourself",
             ["Here is the part the videos bury: the mechanism does not need an audience, a "
              "stranger, or a handshake. Attention, expectation and suggestion are the "
              "working parts, and all three are available when you are the one giving the "
              "instructions. What you lose is the spectacle. What you gain is that you can "
              "point it at something you actually want — sleep, a fear, a habit, the hour "
              "before a difficult conversation.",
              "It is also slower and duller than a street clip, and honest about it: the "
              "effect comes from repetition over weeks, not from one dramatic moment. If "
              "you are in the quarter of people who respond strongly, you will notice "
              "quickly. If three or four honest attempts do nothing, this is probably not "
              "your tool."],
             []],
            ["Where Onira fits",
             ["Onira writes self-hypnosis sessions on your phone and narrates them aloud — "
              "you pick a theme, optionally say what is actually going on, and a model "
              "running on the device writes the script and speaks it. It is the self-"
              "directed side of what you have been watching, aimed at sleep, anxiety, "
              "confidence, habits and the rest.",
              "It does not teach street hypnosis and will not make you a hypnotist. It is "
              "free, can run offline, and then nothing you type leaves the phone."],
             []],
        ],
        "faq": [
            ("Can someone hypnotise me against my will?",
             "No. Suggestion needs your cooperation, and that is why street hypnotists ask "
             "for volunteers rather than picking targets. Someone who does not want to "
             "participate simply does not respond."),
            ("Will I do something embarrassing?",
             "Not something you genuinely object to. People under suggestion decline things "
             "that cross their own lines, which is well documented and also why stage shows "
             "stick to harmless material. The risk at a show is social, not psychological."),
            ("Is the stiff arm proof that someone is hypnotised?",
             "No — it is a suggestibility test. It shows how readily someone accepts a "
             "suggestion, which is useful information, but it is a step before anything "
             "resembling a hypnotic state, not evidence of one."),
            ("Can I learn street hypnosis from Onira?",
             "No, and it is worth being straight about it. Onira writes self-hypnosis "
             "sessions for you to listen to; it does not teach you to hypnotise other "
             "people. If that is what you are after, you want a course, not this app."),
            ("Do people remember what happened?",
             "Yes, in almost every case. Suggested amnesia is a temporary effect in "
             "suggestible people, and it wears off. Waking up with a blank stretch of "
             "missing life is a film convention."),
        ],
    },
    "is_it_safe": {
        "slug": "is-self-hypnosis-safe",
        "nav": "Is it safe?",
        "card": "Safe for most people, with a short list of real exceptions.",
        "title": "Is Self-Hypnosis Safe? | Onira",
        "desc": "The honest risks of self-hypnosis, who should skip it, and the situations "
                "where it needs a doctor first — pregnancy, epilepsy, children and more.",
        "h1": "Is self-hypnosis safe?",
        "lede": "For most people, yes — and the real risks are duller and more specific "
                "than the ones people worry about.",
        "answer": "Self-hypnosis is safe for most healthy adults. You cannot get stuck in "
                  "it, lose control, or be made to do something against your will — those "
                  "are film conventions. The genuine cautions are narrower: never listen "
                  "while driving or operating anything, treat it as a complement rather "
                  "than a replacement for prescribed care, and talk to a doctor first if "
                  "you live with psychosis, a dissociative disorder, bipolar disorder or "
                  "PTSD. For children, epilepsy and pregnancy the answer is usually yes "
                  "with supervision, which is worth asking about rather than assuming.",
        "sections": [
            ["The risks people worry about, and what is actually true",
             ["Almost every fear about hypnosis comes from fiction, so it is worth "
              "clearing them out before the real ones:"],
             ["**Getting stuck.** Not possible. Without a voice guiding you the state "
              "simply fades, or turns into ordinary sleep. The deliberate return to "
              "alertness at the end of a session is for comfort, not rescue.",
              "**Losing control.** Suggestion needs your cooperation. You stay aware, you "
              "remember it, and you decline anything that crosses your own lines — which "
              "is exactly why stage shows ask for volunteers.",
              "**Being reprogrammed without noticing.** Nothing is installed. What "
              "repetition changes is a habit of response, slowly, and only in a direction "
              "you were already pointed.",
              "**Weakening your mind.** There is no evidence that ordinary relaxation and "
              "suggestion harm anyone's judgement, attention or willpower."]],
            ["The risks that are real",
             ["They are less dramatic, and mostly about context rather than the state "
              "itself."],
             ["**Doing it while doing something else.** Never with headphones on while "
              "driving, cycling, cooking or minding a child. This is the most likely way "
              "to come to harm, and it is entirely avoidable.",
              "**Using it instead of treatment.** A session that eases pain or anxiety can "
              "make it tempting to skip an appointment or reduce a prescription. That is "
              "the decision to be most careful about, and it belongs to your doctor.",
              "**Unexpected distress.** Relaxing deeply can let a feeling surface that you "
              "were holding down — grief, anger, a memory. For most people this passes; if "
              "a session reliably leaves you worse, stop and talk to someone qualified.",
              "**Memory.** Suggestion makes recall less reliable, not more. Anything that "
              "offers to recover forgotten events is doing something the evidence does not "
              "support."]],
            ["When to ask a doctor first",
             ["None of these are absolute bans, and most people in these situations use "
              "relaxation tools without trouble. They are the cases where a professional "
              "who knows your history should weigh in before an app does."],
             ["**Psychosis or schizophrenia** — relaxation and suggestion are not "
              "recommended without clinical supervision.",
              "**Dissociative disorders or PTSD** — deep relaxation can trigger "
              "dissociation or intrusive memories. Trauma work belongs with a trained "
              "clinician.",
              "**Bipolar disorder** — generally fine when stable; worth discussing before "
              "using it during an episode.",
              "**Epilepsy** — audio relaxation is not a known seizure trigger, but "
              "conditions differ enough that it is a fair question for your neurologist.",
              "**Pregnancy** — usually fine, and hypnosis for birth preparation is well "
              "established. Mention it at an appointment rather than guessing.",
              "**Children** — self-hypnosis can suit older children with adult guidance. "
              "Onira is written for adults and is not designed for young children."]],
            ["Is it safe for anxiety specifically?",
             ["For everyday anxiety, yes, and it is one of the things guided relaxation is "
              "best at — lowering the physical arousal that feeds the thinking. The "
              "distinction that matters is between everyday anxiety and an anxiety "
              "disorder: the first is a reasonable target for a relaxation tool, the "
              "second is a reasonable target for treatment, and using the tool alongside "
              "that treatment is fine.",
              "One practical note: if listening at bedtime makes you more alert rather "
              "than less, that is common and not a warning sign. A session written for "
              "sleep ends differently from one written for calm."],
             []],
            ["Where Onira fits",
             ["Onira writes self-hypnosis sessions on your phone and narrates them aloud, "
              "for sleep, anxiety, confidence, habits and the rest. Every session ends by "
              "bringing you back fully alert, and every theme page carries the same line "
              "this guide does: it is a relaxation tool, not therapy and not medical "
              "advice.",
              "It is free, can run offline, and then nothing you type leaves the device — which "
              "also means nobody is profiling what you were anxious about."],
             []],
        ],
        "faq": [
            ("Can self-hypnosis make my mental health worse?",
             "It is unlikely for most people, and possible in specific conditions — "
             "psychosis, dissociative disorders, and trauma when approached directly. If "
             "you live with any of those, make it a question for your clinician rather "
             "than an experiment."),
            ("Is it safe to listen every night?",
             "Yes. Daily use is how the effect accumulates, and there is no known "
             "downside to it. The usual limit is practical: a session that keeps you up "
             "reading the screen is worse than the sleep you were after."),
            ("Can I get addicted to it?",
             "No, in the dependence sense. People do get attached to a routine that works, "
             "which is ordinary rather than a problem — unless it is replacing care you "
             "actually need."),
            ("Is it safe for kids?",
             "With adult guidance and age-appropriate material, often yes; relaxation is "
             "used with children in clinical settings. Onira is written for adults, so it "
             "is not the right tool for a young child."),
            ("What should I do if a session upsets me?",
             "End it, open your eyes and come back to the room — that is always available "
             "and nothing keeps you under. If it happens more than once, treat it as a "
             "signal to work with a person rather than an app."),
        ],
    },
    "learn_self_hypnosis": {
        "slug": "how-to-learn-self-hypnosis",
        "nav": "Learning it",
        "card": "What to practise, in what order, and how long it really takes.",
        "title": "Self-Hypnosis for Beginners: How to Learn It | Onira",
        "desc": "A realistic way to learn self-hypnosis on your own: what to practise "
                "first, how long it takes, what going under feels like, and when to stop.",
        "h1": "Self-hypnosis for beginners: how to learn it",
        "lede": "It is a skill with a short syllabus and a slow first fortnight — here is "
                "the order that works and the part everyone gets wrong.",
        "answer": "You can learn self-hypnosis on your own, and most people who get "
                  "anywhere do it in the same order: relax the body deliberately, narrow "
                  "attention onto one thing, then give yourself a specific suggestion and "
                  "repeat it nightly for two or three weeks. Expect the state to feel "
                  "unremarkable — absorbed, like a good book, not unconscious — and judge "
                  "it by whether the target moves, not by how deep it felt. A guided "
                  "recording is the easiest way to start, because reading instructions to "
                  "yourself competes with the relaxing.",
        "sections": [
            ["The order that works",
             ["The pieces are simple. Doing them in this order is what stops the first "
              "week feeling like nothing is happening."],
             ["**Set the situation up.** Somewhere you will not be interrupted, phone "
              "silenced, lying down or sitting back. Deciding to check something halfway "
              "through is what ends most early attempts.",
              "**Relax on purpose, in stages.** Hands, jaw, shoulders, breathing — "
              "longer out than in. This is the part people skip, and it is the part that "
              "makes the rest possible.",
              "**Narrow your attention.** A slow count down from twenty, a single image, "
              "the feeling of your own breathing. One thing, held loosely.",
              "**Give one suggestion, in the present and in the positive.** Not \"I will "
              "not panic\" but \"my breathing stays slow and I stay steady\". Rehearse it "
              "as a scene, in detail, rather than repeating it as a phrase.",
              "**Come back deliberately.** Count up, open your eyes, be fully alert. This "
              "matters for the habit, not for safety."]],
            ["What it actually feels like",
             ["This is where most people conclude they cannot do it. The expectation is "
              "something dramatic — a threshold, a click, a sense of going under. The real "
              "thing is closer to being absorbed in a film: the room recedes a bit, time "
              "gets unreliable, and you could stop at any moment but do not particularly "
              "want to.",
              "Which means feeling nothing special says very little. Judge the fortnight "
              "on the target instead: minutes to fall asleep, whether you started the "
              "avoided task, how a stressful hour went. If the number moves, it is "
              "working, whatever it felt like."],
             []],
            ["How long it takes",
             ["The first sessions are for learning the shape, not for results. A fair "
              "expectation is that relaxing gets noticeably easier within a week, and that "
              "anything you are actually aiming at takes two to three weeks of near-daily "
              "practice to shift.",
              "Responsiveness also varies between people and is fairly stable over a "
              "lifetime — roughly one in four respond strongly, about as many barely "
              "respond at all. If three or four honest attempts do nothing whatsoever, the "
              "reasonable conclusion is that this is not your tool, not that you need to "
              "try harder."],
             []],
            ["Can you learn it from a book, or on your own?",
             ["On your own, yes — it is one of the few things in this field that genuinely "
              "does not need a practitioner. From a book, partly: books are good for "
              "understanding what you are doing and poor as a live guide, because reading "
              "instructions to yourself is the opposite of narrowing your attention.",
              "That is the practical argument for a recording. Something else holds the "
              "structure and the pacing while you do the only part that cannot be "
              "delegated, which is letting it work. Once the shape is familiar, doing it "
              "unaided gets much easier."],
             []],
            ["Learning self-hypnosis is not learning to hypnotise people",
             ["Worth separating, because the searches run together. Hypnotising someone "
              "else is a performance and an interpersonal skill, with consent and "
              "calibration to learn, and it is taught in courses. Self-hypnosis is a "
              "private routine aimed at one of your own problems.",
              "Being good at the second tells you almost nothing about the first, and the "
              "reverse is also true."],
             []],
            ["Where Onira fits",
             ["Onira writes the session for you and narrates it aloud: you pick a theme "
              "and, if you want, type a sentence about what is actually going on. That "
              "removes the two things beginners struggle with — holding the structure, and "
              "finding the words for a suggestion that fits your situation.",
              "It is free, can run offline, and then nothing you type leaves your phone. If you "
              "later want to run sessions in your head without it, that is a fine outcome "
              "and the app will have done its job."],
             []],
        ],
        "faq": [
            ("How long should a session be?",
             "Fifteen to thirty minutes suits most purposes. Shorter works once the skill "
             "is familiar; much longer mostly adds drifting off, which is fine if sleep "
             "was the point and wasted otherwise."),
            ("What time of day is best?",
             "Whenever you can be uninterrupted, with one caveat: sessions aimed at "
             "anything other than sleep end by returning you to full alertness, so "
             "bedtime is not automatically the right slot."),
            ("Do I need to write my own script?",
             "No, and writing one while trying to relax is the classic beginner trap. "
             "Start with something that narrates for you, and write your own later if you "
             "find you want to."),
            ("Can I learn it if my mind never stops?",
             "That is the normal starting condition, not a disqualification. The "
             "staged physical relaxation exists precisely because a racing mind will not "
             "narrow on command — the body goes first and the mind follows."),
            ("Is self-hypnosis the same as meditation?",
             "Related but aimed differently. Meditation trains a general relationship with "
             "your attention; self-hypnosis points that attention at one specific target. "
             "The practice overlaps, the intent does not."),
        ],
    },
}

FR["guide_dir"] = "guides"
FR["ui"]["guides_title"] = "Les questions qu'on se pose"
FR["ui"]["guides_crumb"] = "Guides"
FR["ui"]["guide_answer_title"] = "En bref"
FR["ui"]["guide_cta_title"] = "À essayer ce soir"
FR["guides"] = {
    "fall_asleep": {
        "slug": "s-endormir-avec-l-auto-hypnose",
        "nav": "S'endormir",
        "card": "La méthode, étape par étape, pour les nuits où la tête ne s'arrête pas.",
        "title": "S'endormir avec l'auto-hypnose : la méthode | Onira",
        "desc": "Une méthode d'auto-hypnose étape par étape pour s'endormir quand la tête "
                "tourne, et quoi faire quand ça ne marche pas du premier coup.",
        "h1": "S'endormir avec l'auto-hypnose",
        "lede": "Une méthode concrète pour les nuits où le corps est fatigué et l'esprit "
                "continue de tourner — et ce qu'elle peut, ou non, y changer.",
        "answer": "Allongez-vous, laissez les yeux se fermer et comptez lentement de vingt "
                  "à un, chaque chiffre posé sur une expiration. À chaque chiffre, relâchez "
                  "un endroit précis : la mâchoire, les épaules, les mains. Arrivé à un, "
                  "installez une scène calme et remplissez-la de détails sensoriels. Il ne "
                  "s'agit pas de forcer le sommeil, mais de donner à l'esprit une chose "
                  "lente à faire à la place de celles, rapides, qu'il avait prévues.",
        "sections": [
            ("Pourquoi le compte à rebours fonctionne",
             ["L'insomnie de début de nuit vient rarement d'un manque de fatigue. C'est un "
              "esprit à qui l'on ne donne rien à faire et qui remplit le vide avec demain. "
              "L'auto-hypnose s'adresse directement à ce vide : une tâche lente, répétitive "
              "et juste assez exigeante occupe exactement l'attention qui, sinon, rejouerait "
              "une conversation ou une échéance.",
              "C'est la descente qui compte, plus que le nombre choisi. Compter à rebours "
              "suppose une arrivée, et associer chaque chiffre à une expiration ralentit le "
              "souffle sans avoir à y penser — c'est le levier le plus fiable pour faire "
              "sortir le système nerveux de son réglage de vigilance."],
             []),
            ("La méthode, étape par étape",
             ["Rien là-dedans ne demande d'apprentissage, et rien ne demande d'y croire. Il "
              "faut environ un quart d'heure et l'acceptation de recommencer quand l'esprit "
              "part ailleurs, ce qui arrivera."],
             ["Préparez la pièce d'abord : sombre, fraîche, téléphone retourné. Décider de "
              "vérifier quelque chose en cours de route est ce qui interrompt la plupart des "
              "tentatives.",
              "Allongez-vous sur le dos, bras le long du corps, et prenez trois respirations "
              "plus longues à l'expiration qu'à l'inspiration.",
              "Comptez de vingt à un, chaque chiffre prononcé intérieurement sur l'expiration.",
              "À chaque chiffre, relâchez un endroit : mâchoire, langue, épaules, mains, "
              "ventre, cuisses, pieds. C'est le fait de nommer l'endroit qui le fait lâcher.",
              "À un, choisissez une scène — une plage au crépuscule, un chemin sous les "
              "arbres, une pièce dont vous vous souvenez — et remplissez-la : la "
              "température, le son, ce qu'il y a sous les pieds.",
              "Quand vous vous apercevez que vous êtes reparti dans vos pensées, ne "
              "recommencez pas à vingt. Reprenez le compte là où vous l'aviez laissé."]),
            ("Quand ça ne marche pas",
             ["Les premières tentatives finissent souvent en esprit qui vagabonde, et ce "
              "n'est pas un échec : c'est la façon ordinaire dont l'attention se comporte "
              "avant que la séquence devienne une habitude. Ce qui change le résultat, c'est "
              "la répétition à la même heure, jusqu'à ce que la séquence elle-même serve de "
              "signal.",
              "Si vous êtes encore éveillé au bout d'une vingtaine de minutes, levez-vous, "
              "gardez une lumière basse et faites quelque chose d'ennuyeux jusqu'à ce que le "
              "sommeil revienne. Rester au lit à lutter apprend au corps que le lit est un "
              "endroit où l'on lutte — c'est la seule association qu'il vaille vraiment la "
              "peine de protéger."],
             []),
            ("Ce qu'apporte une séance écrite",
             ["Le faire de mémoire, c'est laisser une partie de soi dérouler les consignes — "
              "donc une partie de soi éveillée. Être guidé par une voix supprime ce travail : "
              "on suit au lieu de se souvenir, et c'est pourquoi les séances guidées "
              "fonctionnent mieux, au coucher, que l'auto-hypnose menée de tête.",
              "Onira écrit la séance sur votre téléphone à partir de ce qui vous empêche "
              "réellement de dormir : si vous tapez que vous rejouez une conversation en "
              "boucle, les images et les suggestions se construisent là-dessus plutôt que "
              "sur une plage générique. Le modèle peut tourner sur l'appareil : rien de ce que "
              "vous écrivez n'est envoyé, et tout fonctionne hors ligne, téléphone retourné "
              "(Onira Cloud existe aussi, si vous préférez)."],
             []),
        ],
        "faq": [
            ("En combien de temps s'endort-on avec cette méthode ?",
             "La plupart de ceux à qui elle convient s'endorment dans la scène plutôt qu'à "
             "la fin du compte, souvent entre quinze et vingt-cinq minutes. Si vous êtes "
             "régulièrement encore éveillé à la fin, c'est un signal à regarder du côté des "
             "heures qui précèdent le coucher, pas une raison d'insister au lit."),
            ("L'auto-hypnose est-elle sans risque le soir ?",
             "Pour un mauvais sommeil ordinaire, oui : c'est de la relaxation guidée, et "
             "l'issue la plus désagréable est de rester éveillé. Ce n'est pas un traitement "
             "d'un trouble du sommeil : une insomnie persistante, une apnée ou une insomnie "
             "avec humeur basse relèvent d'un médecin."),
            ("Puis-je utiliser un enregistrement plutôt que le faire moi-même ?",
             "Oui, et pour s'endormir un enregistrement vaut généralement mieux : il "
             "supprime le travail de mémorisation. Ce qu'un enregistrement ne peut pas "
             "faire, c'est nommer ce qui vous préoccupe ce soir-là — c'est exactement le "
             "vide que comble une séance écrite sur le moment."),
        ],
    },
    "vs_meditation": {
        "slug": "hypnose-ou-meditation",
        "nav": "Hypnose ou méditation",
        "card": "Deux états, deux objectifs — et lequel correspond à ce que vous cherchez.",
        "title": "Hypnose et méditation : quelle différence ? | Onira",
        "desc": "Ce qui sépare vraiment l'hypnose guidée de la méditation, ce que chacune "
                "sait faire, et comment choisir pour le sommeil, l'anxiété ou une habitude.",
        "h1": "Hypnose ou méditation",
        "lede": "De l'extérieur, elles se ressemblent — yeux fermés, souffle lent, une voix "
                "calme — et elles ne visent pas la même chose.",
        "answer": "La méditation entraîne l'attention : on s'exerce à remarquer où l'esprit "
                  "est parti et à revenir, sans chercher à changer ce qu'on trouve. "
                  "L'hypnose utilise un état détendu et focalisé pour répéter quelque chose "
                  "de précis : dormir, rester posé en réunion, ne pas tendre la main vers la "
                  "cigarette. Pour une compétence générale, méditez. Pour travailler une "
                  "chose nommée, une séance d'hypnose est l'outil le plus direct.",
        "sections": [
            ("Ce qui change vraiment",
             ["Les deux pratiques produisent un état physiologique voisin : souffle ralenti, "
              "vigilance abaissée, attention resserrée. La différence est ce qu'on y fait "
              "une fois arrivé. Une méditation vous ramène sans cesse à un point neutre et "
              "ne demande rien au contenu de l'esprit. Une séance d'hypnose prend ce même "
              "état posé et y introduit de la suggestion : des images, des formulations et "
              "des répétitions orientées vers un résultat.",
              "C'est aussi pourquoi l'hypnose est structurée là où la méditation ne l'est "
              "souvent pas. Une séance a un arc : une induction qui installe, un "
              "approfondissement, des images, les suggestions elles-mêmes, un ancrage à "
              "emporter, puis un retour net à l'état de veille. Chaque partie existe pour "
              "que la suivante fonctionne."],
             []),
            ("Ce que chacune sait faire",
             ["Aucune n'est meilleure dans l'absolu. Elles répondent à des questions "
              "différentes, et la façon honnête de choisir, c'est de partir de ce que vous "
              "voulez dans le mois qui vient, pas de celle qui paraît la plus sérieuse."],
             ["La méditation, pour un rapport général à votre attention : moins de "
              "réactivité, plus d'espace entre une émotion et ce qu'on en fait. Le bénéfice "
              "est lent et large.",
              "L'hypnose, pour une cible précise : s'endormir, la peur de l'avion mardi "
              "prochain, les dix premières minutes d'une tâche évitée, une habitude à "
              "interrompre.",
              "La méditation demande d'arrêter de courir après un résultat, ce qui la rend "
              "frustrante précisément quand on en a un.",
              "L'hypnose est faite pour un résultat, ce qui la rend plus facile à commencer "
              "et plus facile à survendre : aucune séance ne réécrit une vie en une fois."]),
            ("Laquelle est la mieux étayée ?",
             ["Les deux ont une vraie littérature, et les deux traînent plus d'enthousiasme "
              "que de preuves à leurs marges. Les programmes fondés sur la pleine conscience "
              "ont le corpus clinique le plus large, surtout autour du stress, de la rechute "
              "dépressive et de la douleur chronique. L'hypnothérapie clinique a un dossier "
              "plus étroit mais réel : la douleur et la détresse pendant un acte médical "
              "sont ses meilleurs résultats, avec des effets utiles sur l'endormissement et "
              "le côlon irritable.",
              "Ce qu'aucune des deux ne peut revendiquer, c'est de remplacer un traitement. "
              "Ce sont des compléments : des choses qui aident à côté d'un suivi, pas à sa "
              "place."],
             []),
            ("Vous n'avez pas à choisir",
             ["Un schéma courant et raisonnable : la méditation comme pratique quotidienne, "
              "et une séance d'hypnose pour la chose précise qui gêne cette semaine. Elles "
              "ne se concurrencent pas ; méditer régulièrement rend même la phase "
              "d'installation d'une séance plus rapide.",
              "Onira se situe du côté de l'hypnose. Vous choisissez la cible, ajoutez une "
              "phrase sur ce qui se passe vraiment, et un modèle qui tourne sur le téléphone "
              "écrit une séance autour de ça, puis la narre — sans compte, sans rien "
              "envoyer, et sans images génériques."],
             []),
        ],
        "faq": [
            ("L'hypnose peut-elle me faire faire quelque chose contre ma volonté ?",
             "Non. En auto-hypnose, vous restez conscient et aux commandes du début à la "
             "fin, et une suggestion qui va contre ce que vous voulez ne prend tout "
             "simplement pas. L'hypnose de spectacle est un divertissement reposant sur des "
             "volontaires prêts à jouer le jeu ; ce n'est pas une séance thérapeutique."),
            ("Laquelle est la meilleure pour l'anxiété ?",
             "Pour l'anxiété comme tendance générale, la méditation a les meilleures données "
             "sur la durée. Pour une situation anxiogène identifiable — un vol, une "
             "présentation, un examen — répéter la scène en hypnose est en général plus "
             "utile que de rester avec le souffle."),
            ("La méditation guidée, est-ce la même chose que l'hypnose ?",
             "C'est ce qui s'en rapproche le plus. Une méditation guidée qui visualise un "
             "résultat et répète des suggestions fait l'essentiel de ce que fait une séance "
             "d'hypnose ; l'étiquette diffère plus que la pratique."),
            ("Quelle est la différence entre hypnose et méditation ?",
             "La méditation entraîne l'attention en général et ne cherche pas à changer ce qu'elle trouve ; l'hypnose utilise un état de calme et de focalisation pour répéter un objectif précis, comme dormir ou arrêter une habitude. L'état physiologique se ressemble, l'intention non. Pour une compétence large, méditez ; pour une chose nommée, l'hypnose est plus directe."),
        ],
    },
    "does_it_work": {
        "slug": "l-auto-hypnose-marche-t-elle",
        "nav": "Est-ce que ça marche ?",
        "card": "Ce que les données soutiennent, ce qu'elles ne soutiennent pas, et pour qui "
                "ça ne marche pas.",
        "title": "L'auto-hypnose marche-t-elle vraiment ? | Onira",
        "desc": "Un point honnête sur ce que l'auto-hypnose sait faire, ce que les données "
                "soutiennent, pour qui elle ne marche pas, et comment le vérifier.",
        "h1": "L'auto-hypnose marche-t-elle vraiment ?",
        "lede": "Oui, pour certaines choses, modérément, et pas pour tout le monde — une "
                "réponse plus terne que celles que donnent d'habitude les deux camps.",
        "answer": "L'auto-hypnose est correctement étayée sur l'endormissement, sur la "
                  "douleur et la détresse pendant un acte médical, et sur la baisse de "
                  "vigilance qui alimente l'anxiété dans une situation donnée. Elle est mal "
                  "étayée comme traitement autonome de quoi que ce soit de clinique, et "
                  "environ une personne sur quatre répond mal à la suggestion, quelle que "
                  "soit la technique. C'est un outil réel au périmètre étroit, ni remède ni "
                  "placebo.",
        "sections": [
            ("Ce qu'elle sait faire",
             ["Les résultats les plus nets sont les moins spectaculaires. S'endormir plus "
              "vite, traverser un soin dentaire ou médical avec moins de détresse, atténuer "
              "une douleur, aborder un événement stressant identifié plus calmement qu'on ne "
              "l'aurait fait. Tout cela a la même forme : un horizon court et une composante "
              "physique que la relaxation déplace réellement.",
              "Le travail sur les habitudes — tabac, ongles rongés, les dix premières "
              "minutes d'une tâche évitée — vient un cran en dessous. Les séances aident, "
              "surtout comme un élément d'un plan plutôt que comme le plan, et l'effet vient "
              "de la répétition, pas de la puissance d'une séance isolée."],
             []),
            ("Ce qu'elle n'est pas",
             ["Ce n'est pas une psychothérapie, et elle ne traite ni la dépression, ni un "
              "trouble anxieux, ni un état de stress post-traumatique, ni un trouble du "
              "comportement alimentaire. Ce n'est pas un moyen de retrouver des souvenirs "
              "oubliés : la suggestion rend la mémoire moins fiable, pas plus. Ce n'est pas "
              "un substitut à un médicament prescrit, et aucune séance honnête ne laissera "
              "entendre le contraire.",
              "Ce n'est pas rapide non plus. Le marketing de l'hypnose s'appuie sur des "
              "séances uniques et spectaculaires ; la réalité est un effet modeste qui "
              "s'accumule avec un usage quotidien sur plusieurs semaines."],
             []),
            ("Pourquoi elle ne marche pas pour tout le monde",
             ["La suggestibilité varie d'une personne à l'autre et reste assez stable au "
              "cours d'une vie. Environ une personne sur quatre répond faiblement à la "
              "suggestion hypnotique quelle que soit la manière dont elle est amenée, et à "
              "peu près autant y répondent fortement. Ce n'est une question ni "
              "d'intelligence ni de volonté, et aucune technique ne fait passer de façon "
              "fiable d'un groupe à l'autre.",
              "La conséquence pratique mérite d'être connue avant de commencer : si trois ou "
              "quatre tentatives honnêtes ne produisent rien du tout, la conclusion "
              "raisonnable est que ce n'est pas votre outil, pas que vous vous y prenez mal."],
             []),
            ("Comment savoir si ça fait quelque chose",
             ["Jugez sur la cible, pas sur la sensation. On s'attend à se sentir hypnotisé "
              "et, la plupart du temps, ça n'arrive pas : de l'intérieur, l'état n'a rien de "
              "remarquable, plus proche d'être absorbé par un livre que de quoi que ce soit "
              "de théâtral. Ne rien ressentir de spécial pendant une séance ne dit presque "
              "rien de son effet.",
              "Choisissez une seule chose mesurable et suivez-la deux semaines : minutes "
              "pour s'endormir, cigarettes dans la journée, tâche commencée ou non. Si le "
              "chiffre bouge, continuez ; sinon, arrêtez et essayez autre chose. C'est un "
              "meilleur test que n'importe quel récit de profondeur atteinte."],
             []),
            ("Où se situe Onira",
             ["Onira est un outil de relaxation et d'auto-hypnose, et n'est délibérément pas "
              "vendue comme davantage. Ce qu'elle change à l'offre habituelle, c'est la "
              "précision : au lieu d'un enregistrement fait pour tout le monde, un modèle "
              "embarqué dans votre téléphone écrit la séance autour du thème choisi et de la "
              "phrase que vous tapez, puis la narre à voix haute.",
              "Tout peut tourner sur l'appareil : ce que vous écrivez de votre vie ne quitte "
              "alors jamais le téléphone. Onira Cloud est une option, seulement avec votre "
              "accord, et ne conserve pas le texte ; aucun compte dans les deux cas. Si vous "
              "allez réellement mal, c'est une conversation à avoir avec une personne, et "
              "aucune application n'est la bonne réponse à ça."],
             []),
        ],
        "faq": [
            ("L'auto-hypnose, n'est-ce pas juste un effet placebo ?",
             "L'attente en fait partie, comme dans une grande partie de la médecine. Mais la "
             "réponse hypnotique se manifeste d'une façon que le placebo seul ne prédit "
             "pas : elle varie selon la suggestibilité de la personne, et l'imagerie "
             "retrouve des changements d'état qui la suivent. Le résumé juste : un effet "
             "réel et modeste, avec une part d'attente par-dessus."),
            ("À quelle fréquence faire une séance ?",
             "Tous les jours, deux à trois semaines, s'il s'agit d'une habitude ou du "
             "sommeil. L'effet est cumulatif, et le meilleur prédicteur d'un résultat reste "
             "de l'avoir réellement fait de façon répétée."),
            ("Peut-on rester bloqué en hypnose ?",
             "Non. Sans voix pour guider, l'état se dissipe simplement ou se transforme en "
             "sommeil. Une séance qui se termine correctement comprend un retour net à "
             "l'état de veille, par confort et non par sécurité."),
        ],
    },
}

ES["guide_dir"] = "guias"
ES["ui"]["guides_title"] = "Preguntas frecuentes"
ES["ui"]["guides_crumb"] = "Guías"
ES["ui"]["guide_answer_title"] = "En corto"
ES["ui"]["guide_cta_title"] = "Pruébalo esta noche"
ES["guides"] = {
    "fall_asleep": {
        "slug": "dormirse-con-autohipnosis",
        "nav": "Dormirse",
        "card": "El método, paso a paso, para las noches en que la cabeza no para.",
        "title": "Dormirse con autohipnosis: el método | Onira",
        "desc": "Un método de autohipnosis paso a paso para dormirse cuando la cabeza no "
                "para, y qué hacer cuando no funciona a la primera.",
        "h1": "Dormirse con autohipnosis",
        "lede": "Un método concreto para las noches en que el cuerpo está cansado y la "
                "cabeza sigue funcionando — y qué puede y qué no puede cambiar.",
        "answer": "Túmbate, deja que se cierren los ojos y cuenta despacio de veinte a uno, "
                  "con cada número apoyado en una espiración. En cada número suelta un sitio "
                  "concreto: la mandíbula, los hombros, las manos. Al llegar a uno, instala "
                  "una escena tranquila y llénala de detalles sensoriales. No se trata de "
                  "forzar el sueño, sino de darle a la mente algo lento que hacer en lugar "
                  "de lo rápido que tenía previsto.",
        "sections": [
            ("Por qué funciona la cuenta atrás",
             ["El insomnio del principio de la noche rara vez es falta de cansancio. Es una "
              "mente a la que no se le ha dado nada que hacer y que ha llenado el hueco con "
              "el día siguiente. La autohipnosis va directa a ese hueco: una tarea lenta, "
              "repetitiva y algo exigente ocupa exactamente la atención que si no estaría "
              "repasando una conversación o una fecha de entrega.",
              "Importa más la bajada que el número. Contar hacia atrás implica una llegada, "
              "y unir cada número a una espiración frena la respiración sin tener que pensar "
              "en respirar, que es la palanca más fiable para sacar al sistema nervioso de "
              "su ajuste de alerta."],
             []),
            ("El método, paso a paso",
             ["Nada de esto requiere entrenamiento ni creer en nada. Requiere un cuarto de "
              "hora y aceptar volver a empezar cuando la mente se vaya, que se irá."],
             ["Prepara antes la habitación: oscura, fresca, el móvil boca abajo. Decidir "
              "mirar algo a mitad de camino es lo que corta la mayoría de los intentos.",
              "Túmbate boca arriba, los brazos a los lados, y haz tres respiraciones más "
              "largas al soltar que al tomar aire.",
              "Cuenta de veinte a uno, cada número dicho por dentro al espirar.",
              "Con cada número suelta un sitio: mandíbula, lengua, hombros, manos, vientre, "
              "muslos, pies. Nombrar el sitio es lo que hace que se suelte.",
              "En el uno, elige una escena — una playa al atardecer, un camino entre "
              "árboles, una habitación que recuerdes — y complétala: la temperatura, el "
              "sonido, lo que hay bajo los pies.",
              "Cuando te des cuenta de que te has ido a pensar, no vuelvas al veinte. Retoma "
              "la cuenta donde la dejaste y sigue."]),
            ("Cuando no funciona",
             ["Los primeros intentos suelen acabar con la mente dispersa, y eso no es un "
              "fracaso: es cómo se comporta la atención antes de que la secuencia se "
              "convierta en costumbre. Lo que cambia el resultado es repetirla a la misma "
              "hora, hasta que la propia secuencia funcione como señal.",
              "Si al cabo de unos veinte minutos sigues despierto, levántate, mantén la luz "
              "baja y haz algo aburrido hasta que vuelva el sueño. Quedarte en la cama "
              "peleando le enseña al cuerpo que la cama es un sitio donde se pelea, y esa es "
              "la única asociación que de verdad conviene proteger."],
             []),
            ("Qué aporta una sesión escrita",
             ["Hacerlo de memoria significa que una parte de ti va ejecutando las "
              "instrucciones, o sea, una parte de ti despierta. Que te guíe una voz elimina "
              "ese trabajo: sigues en lugar de recordar, y por eso las sesiones guiadas "
              "funcionan mejor a la hora de dormir que la autohipnosis de memoria.",
              "Onira escribe la sesión en tu móvil a partir de lo que de verdad te mantiene "
              "despierto: si escribes que no dejas de darle vueltas a una conversación, las "
              "imágenes y las sugestiones se construyen sobre eso y no sobre una playa "
              "genérica. El modelo puede ejecutarse en el dispositivo: nada de lo que escribes "
              "se envía, y todo funciona sin conexión y con el móvil boca abajo (también "
              "existe Onira Cloud, si lo prefieres)."],
             []),
        ],
        "faq": [
            ("¿Cuánto se tarda en dormirse así?",
             "La mayoría de quienes se llevan bien con el método se duermen dentro de la "
             "escena y no al final de la cuenta, a menudo entre los quince y los "
             "veinticinco minutos. Si sigues despierto al final de forma habitual, es una "
             "señal para mirar las horas previas a acostarte, no para insistir en la cama."),
            ("¿Es seguro hacer autohipnosis por la noche?",
             "Para el mal dormir corriente, sí: es relajación guiada y lo peor que suele "
             "pasar es seguir despierto. No es un tratamiento de un trastorno del sueño: un "
             "insomnio persistente, una apnea o un insomnio con ánimo bajo son cosa de un "
             "médico."),
            ("¿Puedo usar una grabación en vez de hacerlo yo?",
             "Sí, y para dormirse una grabación suele ser mejor: quita el trabajo de "
             "recordar los pasos. Lo que una grabación no puede hacer es nombrar lo que te "
             "preocupa esa noche, que es justo el hueco que llena una sesión escrita en el "
             "momento."),
        ],
    },
    "vs_meditation": {
        "slug": "hipnosis-o-meditacion",
        "nav": "Hipnosis o meditación",
        "card": "Dos estados, dos objetivos — y cuál encaja con lo que buscas.",
        "title": "Hipnosis y meditación: diferencias y cuál elegir | Onira",
        "desc": "Qué separa de verdad a la hipnosis guiada de la meditación, para qué sirve "
                "cada una y cómo elegir para el sueño, la ansiedad o un hábito.",
        "h1": "Hipnosis o meditación",
        "lede": "Desde fuera se parecen — ojos cerrados, respiración lenta, una voz "
                "tranquila — y no apuntan a lo mismo.",
        "answer": "La meditación entrena la atención: practicas darte cuenta de adónde se ha "
                  "ido la mente y volver, sin intentar cambiar lo que encuentras. La "
                  "hipnosis usa un estado relajado y enfocado para ensayar algo concreto: "
                  "dormir, mantenerte entero en una reunión, no alargar la mano hacia el "
                  "cigarrillo. Si quieres una habilidad general, medita. Si quieres trabajar "
                  "una cosa con nombre, una sesión de hipnosis es la herramienta directa.",
        "sections": [
            ("Qué cambia realmente",
             ["Las dos prácticas producen un estado fisiológico parecido: respiración más "
              "lenta, menos activación, atención estrechada. La diferencia es qué haces una "
              "vez allí. Una meditación te devuelve una y otra vez a un ancla neutra y no le "
              "pide nada al contenido de la mente. Una sesión de hipnosis toma ese mismo "
              "estado y le mete sugestión: imágenes, frases y ensayos dirigidos a un "
              "resultado.",
              "Por eso también la hipnosis está estructurada y la meditación a menudo no. "
              "Una sesión tiene un arco: una inducción que te instala, una profundización, "
              "imágenes, las sugestiones, un anclaje para llevarte y una vuelta clara al "
              "estado de vigilia. Cada parte existe para que funcione la siguiente."],
             []),
            ("Para qué sirve cada una",
             ["Ninguna es mejor en abstracto. Responden a preguntas distintas, y la forma "
              "honesta de elegir es partir de lo que quieres en el próximo mes, no de cuál "
              "suena más seria."],
             ["La meditación, para la relación general con tu atención: menos reactividad, "
              "más espacio entre una emoción y lo que haces con ella. Rinde despacio y "
              "ancho.",
              "La hipnosis, para una diana concreta: dormirte, el miedo a volar del martes "
              "que viene, los diez primeros minutos de una tarea que evitas, un hábito que "
              "quieres interrumpir.",
              "La meditación pide dejar de perseguir un resultado, que es justo lo que la "
              "hace frustrante cuando tienes uno.",
              "La hipnosis está hecha para un resultado, lo que la hace más fácil de empezar "
              "y más fácil de sobrevender: ninguna sesión reescribe una vida de una vez."]),
            ("¿Cuál está mejor respaldada?",
             ["Las dos tienen literatura real y las dos arrastran más entusiasmo que pruebas "
              "en los bordes. Los programas basados en mindfulness tienen el cuerpo clínico "
              "más amplio, sobre todo en estrés, recaída depresiva y dolor crónico. La "
              "hipnoterapia clínica tiene un expediente más estrecho pero genuino: el dolor "
              "y el malestar durante un procedimiento médico son sus mejores resultados, con "
              "efectos útiles en la conciliación del sueño y en el colon irritable.",
              "Lo que ninguna puede reclamar es sustituir a un tratamiento. Son "
              "complementos: cosas que ayudan junto a un seguimiento, no en su lugar."],
             []),
            ("No hace falta elegir",
             ["Un patrón común y razonable: la meditación como práctica diaria y una sesión "
              "de hipnosis para lo concreto que estorba esta semana. No compiten; meditar a "
              "menudo incluso acelera la fase de instalación de una sesión.",
              "Onira está del lado de la hipnosis. Eliges la diana, añades una frase sobre "
              "lo que pasa de verdad, y un modelo que se ejecuta en el móvil escribe una "
              "sesión alrededor de eso y la narra — sin cuenta, sin enviar nada y sin "
              "imágenes genéricas."],
             []),
        ],
        "faq": [
            ("¿La hipnosis puede hacerme hacer algo que no quiero?",
             "No. En autohipnosis sigues consciente y al mando de principio a fin, y una "
             "sugestión que va contra lo que quieres sencillamente no prende. La hipnosis de "
             "espectáculo es entretenimiento con voluntarios dispuestos a seguir el juego, y "
             "no es lo que es una sesión terapéutica."),
            ("¿Cuál es mejor para la ansiedad?",
             "Para la ansiedad como patrón general, la meditación tiene mejores datos a "
             "largo plazo. Para una situación ansiosa que puedas nombrar — un vuelo, una "
             "presentación, una prueba — ensayarla en una sesión de hipnosis suele ser más "
             "útil que quedarse con la respiración."),
            ("¿La meditación guiada es lo mismo que la hipnosis?",
             "Es lo que más se le acerca. Una meditación guiada que visualiza un resultado y "
             "repite sugestiones hace casi todo lo que hace una sesión de hipnosis; la "
             "etiqueta se diferencia más que la práctica."),
            ("¿Cuál es la diferencia entre hipnosis y meditación?",
             "La meditación entrena la atención en general y no pretende cambiar lo que encuentra; la hipnosis usa un estado de calma y foco para ensayar un objetivo concreto, como dormir o dejar un hábito. El estado fisiológico se parece, la intención no. Para una habilidad amplia, medita; para una cosa con nombre, la hipnosis es más directa."),
        ],
    },
    "does_it_work": {
        "slug": "funciona-la-autohipnosis",
        "nav": "¿Funciona?",
        "card": "Qué respaldan los datos, qué no, y a quién no le funciona.",
        "title": "¿Funciona de verdad la autohipnosis? | Onira",
        "desc": "Una mirada honesta a para qué sirve la autohipnosis, qué respaldan los "
                "datos, a quién no le funciona y cómo comprobar si hace algo.",
        "h1": "¿Funciona de verdad la autohipnosis?",
        "lede": "Sí, para algunas cosas, de forma moderada, y no para todo el mundo — una "
                "respuesta más sosa que la que suele dar cada bando.",
        "answer": "La autohipnosis tiene datos decentes en la conciliación del sueño, en el "
                  "dolor y el malestar durante un procedimiento médico, y en bajar la "
                  "activación que alimenta la ansiedad en una situación concreta. Tiene "
                  "datos flojos como tratamiento por sí sola de nada clínico, y alrededor de "
                  "una persona de cada cuatro responde mal a la sugestión, use la técnica "
                  "que use. Es una herramienta real de alcance estrecho, ni cura ni placebo.",
        "sections": [
            ("Para qué sirve",
             ["Los resultados más claros son los menos espectaculares. Dormirse antes, pasar "
              "un tratamiento dental o médico con menos malestar, rebajar un dolor, llegar a "
              "un acontecimiento estresante identificado más tranquilo de lo que habrías "
              "llegado. Todo eso comparte una forma: horizonte corto y un componente físico "
              "que la relajación mueve de verdad.",
              "El trabajo sobre hábitos — tabaco, uñas, los diez primeros minutos de una "
              "tarea evitada — va un escalón por debajo. Las sesiones ayudan, sobre todo "
              "como una parte de un plan y no como el plan, y el efecto viene de la "
              "repetición, no de que una sesión suelta sea potente."],
             []),
            ("Qué no es",
             ["No es psicoterapia, y no trata la depresión, ni un trastorno de ansiedad, ni "
              "un estrés postraumático, ni un trastorno de la conducta alimentaria. No es "
              "una forma de recuperar recuerdos olvidados: la sugestión vuelve la memoria "
              "menos fiable, no más. No sustituye a un medicamento que te hayan recetado, y "
              "ninguna sesión honesta dará a entender lo contrario.",
              "Tampoco es rápida. El marketing de la hipnosis se apoya en sesiones únicas y "
              "espectaculares; el patrón real es un efecto modesto que se acumula con uso "
              "diario a lo largo de semanas."],
             []),
            ("Por qué no le funciona a todo el mundo",
             ["La sugestionabilidad varía entre personas y es bastante estable a lo largo de "
              "la vida. Alrededor de una de cada cuatro responde débilmente a la sugestión "
              "hipnótica se le presente como se le presente, y más o menos la misma "
              "proporción responde con fuerza. No es cuestión de inteligencia ni de fuerza "
              "de voluntad, y no hay técnica que mueva a alguien de un grupo al otro de "
              "forma fiable.",
              "La consecuencia práctica conviene saberla antes de empezar: si tres o cuatro "
              "intentos honestos no producen absolutamente nada, la conclusión razonable es "
              "que esta no es tu herramienta, no que lo estés haciendo mal."],
             []),
            ("Cómo saber si hace algo",
             ["Júzgalo por la diana, no por la sensación. Uno espera sentirse hipnotizado y "
              "casi nunca ocurre: por dentro el estado no tiene nada de notable, más cerca "
              "de estar absorto en un libro que de nada teatral. No sentir nada especial "
              "durante una sesión dice muy poco sobre si funcionó.",
              "Elige una sola cosa medible y síguela dos semanas: minutos hasta dormirte, "
              "cigarrillos en el día, si empezaste la tarea o no. Si el número se mueve, "
              "sigue; si no, para y prueba otra cosa. Es mejor prueba que cualquier relato "
              "de lo hondo que llegaste."],
             []),
            ("Dónde encaja Onira",
             ["Onira es una herramienta de relajación y autohipnosis, y deliberadamente no "
              "se vende como más. Lo que cambia respecto a la oferta habitual es la "
              "precisión: en lugar de una grabación hecha para todo el mundo, un modelo "
              "dentro de tu móvil escribe la sesión alrededor del tema que eliges y de la "
              "frase que escribes, y luego la narra en voz alta.",
              "Todo puede ejecutarse en el dispositivo, y entonces lo que escribes sobre tu "
              "vida nunca sale del móvil. Onira Cloud es una opción, solo con tu permiso, y "
              "no guarda el texto; sin cuenta en ningún caso. Si estás "
              "pasándolo mal de verdad, esa es una conversación para tener con una persona, "
              "y ninguna aplicación es la respuesta correcta a eso."],
             []),
        ],
        "faq": [
            ("¿La autohipnosis no es solo efecto placebo?",
             "La expectativa forma parte, como en buena parte de la medicina. Pero la "
             "respuesta hipnótica aparece de formas que el placebo por sí solo no predice: "
             "varía según la sugestionabilidad de la persona, y la neuroimagen encuentra "
             "cambios de estado que la acompañan. El resumen justo: un efecto real y "
             "modesto, con una parte de expectativa encima."),
            ("¿Con qué frecuencia conviene hacer una sesión?",
             "A diario, dos o tres semanas, si trabajas un hábito o el sueño. El efecto es "
             "acumulativo, y el mejor predictor de sacar algo sigue siendo haberlo hecho de "
             "verdad y de forma repetida."),
            ("¿Se puede uno quedar atrapado en hipnosis?",
             "No. Sin una voz que guíe, el estado simplemente se disuelve o se convierte en "
             "sueño. Que una sesión termine con una vuelta clara al estado de vigilia es por "
             "comodidad, no por seguridad."),
        ],
    },
}

FR["guides"]["street_hypnosis"] = {
    "slug": "comment-fonctionne-l-hypnose-de-rue",
    "nav": "Hypnose de rue",
    "card": "Réelle, mais pas du contrôle mental — et le même mécanisme agit sur soi.",
    "title": "Hypnose de rue : comment ça marche, est-ce réel ? | Onira",
    "desc": "Ce qui se passe vraiment dans l'hypnose de rue : le bras raide, la poignée "
            "de main, pourquoi ça marche sur certains et pas sur d'autres, et ce que dit la loi.",
    "h1": "Comment fonctionne l'hypnose de rue",
    "lede": "Le bras raide, la poignée de main figée, le volontaire qui oublie son propre "
            "prénom — ce qui se passe vraiment, et ce qui est réel.",
    "answer": "L'hypnose de rue est réelle, et ce n'est pas du contrôle mental. "
              "L'hypnotiseur s'appuie sur la suggestion, l'attente et la volonté du "
              "volontaire de jouer le jeu — plus un tri rapide qui repère ceux qui "
              "répondent fortement, soit environ une personne sur quatre. Personne n'est "
              "contrôlé, personne n'en perd le souvenir, et personne ne fait ce qu'il "
              "refuserait vraiment. Le même mécanisme, sans le théâtre, est celui de "
              "l'auto-hypnose quand vous le dirigez vers vous-même.",
    "sections": [
        ["Ce qui se passe réellement",
         ["L'hypnose, c'est de l'attention focalisée plus de la suggestion. Rétrécissez "
          "assez l'attention de quelqu'un, donnez-lui une attente claire de ce qui va "
          "arriver, et les suggestions sont suivies avant que le contrôle critique habituel "
          "n'intervienne. C'est tout le mécanisme, au coin d'une rue comme en séance.",
          "La version de rue ajoute deux choses qu'un enregistrement ne peut pas offrir. "
          "D'abord une personne engagée socialement : elle s'est arrêtée, elle a accepté, "
          "on la regarde, et reculer serait gênant. Ensuite la sélection — l'hypnotiseur "
          "essaie plusieurs personnes et garde celles qui répondent, ce qui explique que "
          "les vidéos ne montrent que des réussites."],
         []],
        ["Le bras raide et la poignée de main figée",
         ["Les numéros classiques sont moins mystérieux qu'ils n'en ont l'air, et chacun "
          "a une fonction :"],
         ["**Tests de suggestibilité** — le bras qui ne plie plus, les mains collées, les "
          "paupières qui ne s'ouvrent pas. Ils viennent en premier car ils indiquent à "
          "l'hypnotiseur la réceptivité de la personne avant de tenter plus grand.",
          "**Convaincants** — les mêmes tests, avec un second rôle. Sentir son propre bras "
          "refuser de plier est bien plus persuasif que de se l'entendre annoncer, et cette "
          "croyance renforce la suggestion suivante.",
          "**Interruption de schéma** — l'induction par la poignée de main. Un geste social "
          "automatique est lancé puis interrompu, laissant une demi-seconde de vide, dans "
          "laquelle on glisse une consigne claire. C'est la surprise utilisée comme une "
          "porte, pas un mot magique.",
          "**Adhésion et rapport** — l'ingrédient le moins glamour. Le volontaire veut que "
          "ça marche. Ce n'est pas de la triche : le vouloir fait partie du fonctionnement "
          "même de la suggestion."]],
        ["Est-ce réel, ou ce sont des acteurs ?",
         ["Surtout réel, avec la réserve que vous regardez un montage. La réceptivité à la "
          "suggestion hypnotique varie d'une personne à l'autre et reste assez stable au fil "
          "de la vie : environ une personne sur quatre répond fortement, à peu près autant "
          "répondent à peine, et les autres se situent entre les deux. L'hypnotiseur de rue "
          "trouve le premier groupe et le filme.",
          "Ce qui n'est pas réel, c'est la perte de soi. Les volontaires restent conscients, "
          "s'en souviennent ensuite, et peuvent arrêter quand ils le décident. Le moment "
          "spectaculaire — quelqu'un incapable de retrouver son nom pendant dix secondes — "
          "est une suggestion temporaire à laquelle on se prête, pas un interrupteur."],
         []],
        ["L'hypnose est-elle illégale ?",
         ["La pratiquer est en général légal ; c'est la représentation publique qui est "
          "encadrée, pas la chose elle-même. Le Royaume-Uni est l'exemple le plus net : le "
          "Hypnotism Act de 1952 exige une licence de la collectivité locale avant toute "
          "hypnose donnée en spectacle. Ailleurs, les règles varient selon le pays, parfois "
          "la ville, et certains endroits limitent qui peut utiliser l'hypnose en contexte "
          "clinique.",
          "Plus important que la licence, il y a le consentement. Hypnotiser un inconnu qui "
          "n'a pas clairement accepté n'est pas une blague, et « il a dit oui après que j'ai "
          "commencé » n'est pas un accord. Si vous essayez, demandez d'abord, acceptez un "
          "non, et laissez tranquille toute personne qui semble mal à l'aise."],
         []],
        ["Ce que cela signifie si vous voulez essayer sur vous",
         ["Voici ce que les vidéos cachent : le mécanisme n'a besoin ni de public, ni "
          "d'inconnu, ni de poignée de main. L'attention, l'attente et la suggestion sont "
          "les pièces qui travaillent, et les trois sont disponibles quand c'est vous qui "
          "donnez les consignes. Vous perdez le spectacle. Vous gagnez de pouvoir viser "
          "quelque chose que vous voulez vraiment — le sommeil, une peur, une habitude, "
          "l'heure avant une conversation difficile.",
          "C'est aussi plus lent et plus terne qu'un extrait de rue, et il faut le dire : "
          "l'effet vient de la répétition sur des semaines, pas d'un moment spectaculaire. "
          "Si vous faites partie du quart qui répond fortement, vous le remarquerez vite. "
          "Si trois ou quatre essais sérieux ne donnent rien, ce n'est probablement pas "
          "votre outil."],
         []],
        ["Où se situe Onira",
         ["Onira écrit des séances d'auto-hypnose sur votre téléphone et les narre à voix "
          "haute : vous choisissez un thème, vous précisez, si vous voulez, ce qui se passe "
          "vraiment, et un modèle, sur l'appareil ou sur Onira Cloud, écrit le script et le dit. "
          "C'est le versant autodirigé de ce que vous venez de regarder, tourné vers le "
          "sommeil, l'anxiété, la confiance, les habitudes et le reste.",
          "Onira n'enseigne pas l'hypnose de rue et ne fera pas de vous un hypnotiseur. "
          "L'app est gratuite, peut fonctionner hors ligne, et alors rien de ce que vous "
          "écrivez ne quitte le téléphone."],
         []],
    ],
    "faq": [
        ("Quelqu'un peut-il m'hypnotiser contre mon gré ?",
         "Non. La suggestion exige votre coopération, et c'est pourquoi les hypnotiseurs de "
         "rue demandent des volontaires au lieu de choisir des cibles. Qui ne veut pas "
         "participer ne répond tout simplement pas."),
        ("Vais-je faire quelque chose de gênant ?",
         "Rien que vous refusiez vraiment. Sous suggestion, on décline ce qui franchit ses "
         "propres limites, c'est bien documenté et c'est aussi pourquoi les spectacles "
         "restent sur des choses inoffensives. Le risque est social, pas psychologique."),
        ("Le bras raide prouve-t-il qu'on est hypnotisé ?",
         "Non — c'est un test de suggestibilité. Il montre la facilité avec laquelle on "
         "accepte une suggestion, une information utile, mais c'est une étape avant tout "
         "état hypnotique, pas une preuve de celui-ci."),
        ("Puis-je apprendre l'hypnose de rue avec Onira ?",
         "Non, autant être franc. Onira écrit des séances d'auto-hypnose à écouter ; elle ne "
         "vous apprend pas à hypnotiser les autres. Si c'est ce que vous cherchez, il vous "
         "faut une formation, pas cette app."),
        ("Les gens se souviennent-ils de ce qui s'est passé ?",
         "Oui, presque toujours. L'amnésie suggérée est un effet temporaire chez les "
         "personnes suggestibles, et elle s'estompe. Se réveiller avec un trou dans sa vie "
         "est une convention de cinéma."),
    ],
}
FR["guides"]["is_it_safe"] = {
    "slug": "l-auto-hypnose-est-elle-sans-danger",
    "nav": "Est-ce sans danger ?",
    "card": "Sans danger pour la plupart, avec une courte liste d'exceptions réelles.",
    "title": "L'auto-hypnose est-elle dangereuse ? | Onira",
    "desc": "Les vrais risques de l'auto-hypnose, qui doit s'en abstenir, et les situations "
            "où il faut un avis médical d'abord — grossesse, épilepsie, enfants et plus.",
    "h1": "L'auto-hypnose est-elle sans danger ?",
    "lede": "Pour la plupart des gens, oui — et les vrais risques sont plus ternes et plus "
            "précis que ceux dont on s'inquiète.",
    "answer": "L'auto-hypnose est sans danger pour la plupart des adultes en bonne santé. "
              "On ne peut pas rester coincé dedans, perdre le contrôle ou être poussé à "
              "faire ce qu'on refuse — ce sont des conventions de cinéma. Les vraies "
              "précautions sont plus étroites : ne jamais écouter en conduisant ou en "
              "utilisant une machine, la traiter comme un complément et non un remplacement "
              "d'un soin prescrit, et demander l'avis d'un médecin d'abord en cas de "
              "psychose, de trouble dissociatif, de trouble bipolaire ou de TSPT. Pour les "
              "enfants, l'épilepsie et la grossesse, la réponse est souvent oui avec "
              "accompagnement : à demander plutôt qu'à supposer.",
    "sections": [
        ["Les risques dont on s'inquiète, et ce qui est vrai",
         ["Presque toutes les craintes viennent de la fiction ; autant les écarter avant "
          "les vraies :"],
         ["**Rester coincé.** Impossible. Sans voix pour vous guider, l'état s'estompe ou "
          "devient un sommeil ordinaire. Le retour à l'alerte en fin de séance est là pour "
          "le confort, pas pour un sauvetage.",
          "**Perdre le contrôle.** La suggestion demande votre coopération. Vous restez "
          "conscient, vous vous en souvenez, et vous refusez ce qui franchit vos limites — "
          "c'est exactement pourquoi les spectacles demandent des volontaires.",
          "**Être reprogrammé sans s'en rendre compte.** Rien n'est installé. Ce que la "
          "répétition modifie, c'est une habitude de réponse, lentement, et seulement dans "
          "une direction où vous alliez déjà.",
          "**Affaiblir son esprit.** Rien ne montre que la relaxation et la suggestion "
          "ordinaires nuisent au jugement, à l'attention ou à la volonté."]],
        ["Les risques qui sont réels",
         ["Ils sont moins spectaculaires, et tiennent surtout au contexte plus qu'à "
          "l'état lui-même."],
         ["**La pratiquer en faisant autre chose.** Jamais avec un casque en conduisant, à "
          "vélo, en cuisinant ou en gardant un enfant. C'est la façon la plus probable de "
          "se faire du mal, et elle est entièrement évitable.",
          "**L'utiliser à la place d'un traitement.** Une séance qui apaise la douleur ou "
          "l'anxiété peut donner envie de sauter un rendez-vous ou de réduire une "
          "ordonnance. C'est la décision la plus délicate, et elle revient à votre médecin.",
          "**Une détresse inattendue.** Se détendre profondément peut laisser remonter une "
          "émotion retenue — chagrin, colère, souvenir. Pour la plupart cela passe ; si une "
          "séance vous laisse régulièrement plus mal, arrêtez et parlez à un professionnel.",
          "**La mémoire.** La suggestion rend le souvenir moins fiable, pas plus. Tout ce "
          "qui promet de retrouver des événements oubliés fait quelque chose que les "
          "preuves ne soutiennent pas."]],
        ["Quand demander d'abord l'avis d'un médecin",
         ["Aucun de ces cas n'est une interdiction absolue, et la plupart des personnes "
          "concernées utilisent des outils de relaxation sans problème. Ce sont les cas où "
          "un professionnel qui connaît votre histoire doit se prononcer avant une app."],
         ["**Psychose ou schizophrénie** — relaxation et suggestion déconseillées sans "
          "suivi clinique.",
          "**Troubles dissociatifs ou TSPT** — la relaxation profonde peut déclencher une "
          "dissociation ou des souvenirs intrusifs. Le travail sur le trauma appartient à "
          "un clinicien formé.",
          "**Trouble bipolaire** — en général sans problème quand il est stable ; à discuter "
          "avant de l'utiliser pendant un épisode.",
          "**Épilepsie** — la relaxation audio n'est pas un déclencheur connu de crise, mais "
          "les situations diffèrent assez pour en parler à votre neurologue.",
          "**Grossesse** — en général sans problème, et l'hypnose de préparation à la "
          "naissance est bien établie. Mentionnez-le lors d'un rendez-vous plutôt que de "
          "deviner.",
          "**Enfants** — l'auto-hypnose peut convenir à des enfants plus grands avec un "
          "adulte. Onira est écrite pour les adultes et n'est pas conçue pour les jeunes "
          "enfants."]],
        ["Est-ce sûr pour l'anxiété en particulier ?",
         ["Pour l'anxiété du quotidien, oui, et c'est l'une des choses que la relaxation "
          "guidée fait le mieux — baisser l'activation physique qui nourrit les pensées. La "
          "distinction qui compte est entre l'anxiété ordinaire et un trouble anxieux : la "
          "première est une cible raisonnable pour un outil de relaxation, la seconde pour "
          "un traitement, et utiliser l'outil en complément de ce traitement est tout à fait "
          "acceptable.",
          "Une remarque pratique : si écouter au coucher vous rend plus alerte au lieu de "
          "moins, c'est courant et ce n'est pas un signe d'alerte. Une séance écrite pour "
          "le sommeil ne se termine pas comme une séance pour le calme."],
         []],
        ["Où se situe Onira",
         ["Onira écrit des séances d'auto-hypnose sur votre téléphone et les narre à voix "
          "haute, pour le sommeil, l'anxiété, la confiance, les habitudes et le reste. "
          "Chaque séance se termine par un retour complet à l'état d'alerte, et chaque page "
          "de thème porte la même mention que ce guide : c'est un outil de relaxation, pas "
          "une thérapie ni un avis médical.",
          "L'app est gratuite, peut fonctionner hors ligne, et alors rien de ce que vous "
          "écrivez ne quitte l'appareil — ce qui signifie aussi que personne ne dresse le profil de ce "
          "qui vous inquiétait."],
         []],
    ],
    "faq": [
        ("L'auto-hypnose peut-elle aggraver ma santé mentale ?",
         "C'est peu probable pour la plupart des gens, et possible dans des situations "
         "précises — psychose, troubles dissociatifs, et trauma abordé de front. Si vous "
         "êtes concerné, faites-en une question pour votre clinicien plutôt qu'une "
         "expérience."),
        ("Est-ce sans danger d'écouter chaque soir ?",
         "Oui. L'usage quotidien est ce qui fait s'accumuler l'effet, et on ne lui connaît "
         "aucun inconvénient. La limite est pratique : une séance qui vous garde devant "
         "l'écran est pire que le sommeil que vous cherchiez."),
        ("Peut-on en devenir dépendant ?",
         "Non, au sens d'une dépendance. On s'attache à une routine qui marche, ce qui est "
         "ordinaire — sauf si elle remplace un soin dont vous avez réellement besoin."),
        ("Est-ce sûr pour les enfants ?",
         "Avec un adulte et un contenu adapté à l'âge, souvent oui ; la relaxation est "
         "utilisée avec des enfants en milieu clinique. Onira est écrite pour les adultes, "
         "ce n'est donc pas l'outil pour un jeune enfant."),
        ("Que faire si une séance me bouleverse ?",
         "L'arrêter, ouvrir les yeux et revenir dans la pièce — c'est toujours possible et "
         "rien ne vous retient. Si cela se reproduit, voyez-y le signe qu'il vaut mieux "
         "travailler avec une personne qu'avec une app."),
    ],
}
FR["guides"]["learn_self_hypnosis"] = {
    "slug": "apprendre-l-auto-hypnose",
    "nav": "Apprendre",
    "card": "Quoi pratiquer, dans quel ordre, et combien de temps ça prend vraiment.",
    "title": "Auto-hypnose pour débutants : comment apprendre | Onira",
    "desc": "Une façon réaliste d'apprendre l'auto-hypnose seul : quoi pratiquer d'abord, "
            "combien de temps cela prend, ce que l'on ressent, et quand s'arrêter.",
    "h1": "Auto-hypnose pour débutants : comment l'apprendre",
    "lede": "C'est une compétence au programme court et aux deux premières semaines lentes "
            "— voici l'ordre qui marche et ce que tout le monde rate.",
    "answer": "On peut apprendre l'auto-hypnose seul, et ceux qui y arrivent suivent presque "
              "tous le même ordre : détendre le corps volontairement, resserrer l'attention "
              "sur une seule chose, puis se donner une suggestion précise et la répéter "
              "chaque soir pendant deux ou trois semaines. Attendez-vous à un état banal — "
              "absorbé comme devant un bon livre, pas inconscient — et jugez-le à ce que "
              "la cible bouge, pas à la profondeur ressentie. Un enregistrement guidé est la "
              "façon la plus simple de commencer, car se lire les consignes à soi-même "
              "gêne la détente.",
    "sections": [
        ["L'ordre qui marche",
         ["Les éléments sont simples. Les faire dans cet ordre évite que la première "
          "semaine donne l'impression que rien ne se passe."],
         ["**Préparer le cadre.** Un endroit sans interruption, téléphone en silencieux, "
          "allongé ou adossé. Décider de vérifier quelque chose en cours de route met fin à "
          "la plupart des premiers essais.",
          "**Se détendre exprès, par étapes.** Mains, mâchoire, épaules, respiration — plus "
          "longue à l'expiration. Beaucoup sautent cette étape, et c'est elle qui rend le "
          "reste possible.",
          "**Resserrer l'attention.** Un compte à rebours lent depuis vingt, une image "
          "unique, la sensation de sa propre respiration. Une seule chose, tenue sans "
          "effort.",
          "**Donner une seule suggestion, au présent et en positif.** Pas « je ne paniquerai "
          "pas » mais « ma respiration reste lente et je reste stable ». La répéter comme "
          "une scène, en détail, plutôt que comme une phrase.",
          "**Revenir volontairement.** Compter jusqu'à vingt, ouvrir les yeux, être "
          "pleinement alerte. Cela compte pour l'habitude, pas pour la sécurité."]],
        ["Ce que l'on ressent vraiment",
         ["C'est là que la plupart concluent qu'ils en sont incapables. On attend quelque "
          "chose de spectaculaire — un seuil, un déclic, la sensation de sombrer. Le réel "
          "ressemble plutôt à être absorbé par un film : la pièce s'efface un peu, le temps "
          "devient flou, et l'on pourrait s'arrêter à tout moment sans en avoir envie.",
          "Donc ne rien ressentir de spécial ne dit pas grand-chose. Jugez plutôt les deux "
          "semaines sur la cible : minutes pour s'endormir, tâche évitée enfin commencée, "
          "déroulé d'une heure stressante. Si le chiffre bouge, ça marche, quelle que soit "
          "la sensation."],
         []],
        ["Combien de temps cela prend",
         ["Les premières séances servent à apprendre la forme, pas à obtenir un résultat. "
          "On peut raisonnablement s'attendre à ce que se détendre devienne nettement plus "
          "facile en une semaine, et à ce que la cible visée demande deux à trois semaines "
          "de pratique quasi quotidienne.",
          "La réceptivité varie aussi d'une personne à l'autre et reste assez stable toute "
          "la vie — environ une personne sur quatre répond fortement, autant à peine. Si "
          "trois ou quatre essais sérieux ne donnent strictement rien, la conclusion "
          "raisonnable est que ce n'est pas votre outil, pas qu'il faut essayer plus fort."],
         []],
        ["Peut-on apprendre seul, ou dans un livre ?",
         ["Seul, oui — c'est l'une des rares choses de ce domaine qui ne demande vraiment "
          "pas de praticien. Dans un livre, en partie : les livres aident à comprendre ce "
          "qu'on fait mais guident mal en direct, car se lire les consignes est le contraire "
          "de resserrer l'attention.",
          "C'est l'argument pratique pour un enregistrement. Quelque chose d'autre tient la "
          "structure et le rythme pendant que vous faites la seule part non déléguable : "
          "laisser faire. Une fois la forme familière, s'en passer devient bien plus facile."],
         []],
        ["Apprendre l'auto-hypnose, ce n'est pas apprendre à hypnotiser",
         ["À distinguer, car les recherches se mélangent. Hypnotiser quelqu'un d'autre est "
          "une performance et une compétence relationnelle, avec le consentement et "
          "l'ajustement à apprendre, et cela s'enseigne en formation. L'auto-hypnose est une "
          "routine privée tournée vers l'un de vos propres problèmes.",
          "Être bon dans la seconde ne dit presque rien de la première, et inversement."],
         []],
        ["Où se situe Onira",
         ["Onira écrit la séance pour vous et la narre à voix haute : vous choisissez un "
          "thème et, si vous voulez, tapez une phrase sur ce qui se passe vraiment. Cela "
          "supprime les deux difficultés des débutants — tenir la structure, et trouver les "
          "mots d'une suggestion adaptée à votre situation.",
          "L'app est gratuite, peut fonctionner hors ligne, et alors rien de ce que vous "
          "écrivez ne quitte votre téléphone. Si vous voulez ensuite faire vos séances de tête sans "
          "elle, c'est un bon résultat et l'app aura fait son travail."],
         []],
    ],
    "faq": [
        ("Quelle durée pour une séance ?",
         "Quinze à trente minutes conviennent à la plupart des usages. Plus court marche "
         "une fois la compétence acquise ; beaucoup plus long ajoute surtout de la somnolence, "
         "utile si le sommeil était le but, perdue sinon."),
        ("Quel moment de la journée est le meilleur ?",
         "Celui où vous ne serez pas dérangé, avec une réserve : les séances qui ne visent "
         "pas le sommeil se terminent par un retour à l'alerte, donc le coucher n'est pas "
         "toujours le bon créneau."),
        ("Dois-je écrire mon propre script ?",
         "Non, et en écrire un en essayant de se détendre est le piège classique du "
         "débutant. Commencez avec quelque chose qui narre pour vous, et écrivez le vôtre "
         "plus tard si l'envie vient."),
        ("Puis-je apprendre si mon esprit ne s'arrête jamais ?",
         "C'est la situation de départ normale, pas une disqualification. La relaxation "
         "physique par étapes existe justement parce qu'un esprit emballé ne se resserre "
         "pas sur commande — le corps passe d'abord et l'esprit suit."),
        ("L'auto-hypnose, est-ce la même chose que la méditation ?",
         "Proche, mais orientée autrement. La méditation entraîne un rapport général à "
         "l'attention ; l'auto-hypnose dirige cette attention vers une cible précise. La "
         "pratique se recoupe, l'intention non."),
    ],
}

ES["guides"]["street_hypnosis"] = {
    "slug": "como-funciona-la-hipnosis-callejera",
    "nav": "Hipnosis callejera",
    "card": "Real, pero no es control mental — y el mismo mecanismo funciona contigo.",
    "title": "Cómo funciona la hipnosis callejera (¿es real?) | Onira",
    "desc": "Qué ocurre de verdad en la hipnosis callejera: el brazo rígido, el apretón de "
            "manos, por qué funciona con unos y con otros no, y qué dice la ley.",
    "h1": "Cómo funciona la hipnosis callejera",
    "lede": "El brazo rígido, el apretón de manos congelado, el voluntario que olvida su "
            "propio nombre — qué pasa ahí y cuánto es real.",
    "answer": "La hipnosis callejera es real, y no es control mental. El hipnotizador usa "
              "sugestión, expectativa y la disposición del voluntario a seguir el juego — "
              "más un filtro rápido que encuentra a quienes responden con fuerza, más o "
              "menos una de cada cuatro personas. Nadie es controlado, nadie pierde el "
              "recuerdo y nadie hace algo que rechazaría de verdad. El mismo mecanismo, "
              "sin el teatro, es el que usa la autohipnosis cuando lo diriges hacia ti.",
    "sections": [
        ["Qué ocurre realmente",
         ["La hipnosis es atención enfocada más sugestión. Si estrechas lo bastante la "
          "atención de alguien y le das una expectativa clara de lo que va a pasar, las "
          "sugestiones se cumplen antes de que intervenga el filtro crítico habitual. Ese "
          "es todo el mecanismo, en una esquina o en una sesión.",
          "La versión callejera añade dos cosas que una grabación no puede dar. Primero, "
          "una persona comprometida socialmente: se paró, aceptó, la miran, y echarse atrás "
          "sería incómodo. Segundo, la selección — el hipnotizador prueba con varias "
          "personas y se queda con las que responden, por eso los vídeos son todo éxitos."],
         []],
        ["El brazo rígido y el apretón de manos congelado",
         ["Los números clásicos son menos misteriosos de lo que parecen, y cada uno tiene "
          "una función:"],
         ["**Pruebas de sugestionabilidad** — el brazo que no se dobla, las manos pegadas, "
          "los párpados que no se abren. Van primero porque dicen al hipnotizador cuánto "
          "responde alguien antes de intentar algo mayor.",
          "**Convencedores** — las mismas pruebas, con un segundo trabajo. Sentir que tu "
          "propio brazo se niega a doblarse convence mucho más que oírlo anunciar, y esa "
          "creencia refuerza la siguiente sugestión.",
          "**Interrupción de patrón** — la inducción del apretón de manos. Se inicia una "
          "acción social automática y se corta a la mitad, dejando medio segundo en blanco "
          "en el que se cuela una instrucción clara. Es la sorpresa usada como puerta, no "
          "una palabra mágica.",
          "**Colaboración y rapport** — el ingrediente menos vistoso. El voluntario quiere "
          "que funcione. No es trampa: quererlo es parte de cómo funciona la sugestión."]],
        ["¿Es real o son actores?",
         ["Sobre todo real, con la salvedad de que estás viendo un montaje. La respuesta a "
          "la sugestión hipnótica varía entre personas y es bastante estable a lo largo de "
          "la vida: una de cada cuatro responde con fuerza, otra proporción parecida casi "
          "no responde y el resto está en medio. El hipnotizador callejero encuentra al "
          "primer grupo y lo graba.",
          "Lo que no es real es la pérdida de uno mismo. Los voluntarios siguen conscientes, "
          "lo recuerdan después y pueden parar cuando decidan. La parte dramática — alguien "
          "incapaz de recordar su nombre diez segundos — es una sugestión temporal a la "
          "que se presta, no un interruptor."],
         []],
        ["¿Es ilegal la hipnosis?",
         ["Practicarla es en general legal; lo que se regula es hacerla en público como "
          "espectáculo, no la técnica. El Reino Unido es el ejemplo más claro: la "
          "Hypnotism Act de 1952 exige una licencia municipal para hipnotizar como "
          "entretenimiento público. En otros lugares las reglas varían según el país y a "
          "veces la ciudad, y algunos restringen quién puede usar hipnosis en un contexto "
          "clínico.",
          "Más importante que la licencia es el consentimiento. Hipnotizar a un "
          "desconocido que no ha aceptado claramente no es una broma, y «dijo que sí "
          "cuando ya había empezado» no es aceptar. Si lo pruebas, pregunta antes, acepta "
          "un no y deja en paz a quien parezca incómodo."],
         []],
        ["Qué significa si quieres probarlo contigo",
         ["Esto es lo que los vídeos esconden: el mecanismo no necesita público, un "
          "desconocido ni un apretón de manos. Atención, expectativa y sugestión son las "
          "piezas que trabajan, y las tres están disponibles cuando eres tú quien da las "
          "instrucciones. Pierdes el espectáculo. Ganas poder apuntar a algo que de verdad "
          "quieres — dormir, un miedo, un hábito, la hora antes de una conversación difícil.",
          "También es más lento y más sobrio que un vídeo callejero, y hay que decirlo: el "
          "efecto viene de la repetición durante semanas, no de un momento dramático. Si "
          "estás en el cuarto que responde con fuerza, lo notarás pronto. Si tres o cuatro "
          "intentos honestos no hacen nada, probablemente no es tu herramienta."],
         []],
        ["Dónde encaja Onira",
         ["Onira escribe sesiones de autohipnosis en tu teléfono y las narra en voz alta: "
          "eliges un tema, cuentas si quieres qué pasa de verdad, y un modelo, en el "
          "dispositivo o en Onira Cloud, escribe el guion y lo dice. Es el lado autodirigido de lo que "
          "has estado viendo, orientado al sueño, la ansiedad, la confianza, los hábitos y "
          "lo demás.",
          "No enseña hipnosis callejera ni te convertirá en hipnotizador. Es gratis, "
          "puede funcionar sin conexión, y entonces nada de lo que escribes sale del teléfono."],
         []],
    ],
    "faq": [
        ("¿Puede alguien hipnotizarme contra mi voluntad?",
         "No. La sugestión necesita tu cooperación, y por eso los hipnotizadores "
         "callejeros piden voluntarios en vez de elegir víctimas. Quien no quiere "
         "participar, sencillamente no responde."),
        ("¿Haré algo vergonzoso?",
         "Nada a lo que te opongas de verdad. Bajo sugestión se rechaza lo que cruza los "
         "propios límites, está bien documentado y es también por eso que los espectáculos "
         "se quedan en material inofensivo. El riesgo es social, no psicológico."),
        ("¿Prueba el brazo rígido que alguien está hipnotizado?",
         "No — es una prueba de sugestionabilidad. Muestra con qué facilidad se acepta una "
         "sugestión, información útil, pero es un paso previo a cualquier estado hipnótico, "
         "no una evidencia de él."),
        ("¿Puedo aprender hipnosis callejera con Onira?",
         "No, y conviene decirlo claro. Onira escribe sesiones de autohipnosis para que "
         "las escuches; no te enseña a hipnotizar a otros. Si buscas eso, necesitas un "
         "curso, no esta app."),
        ("¿La gente recuerda lo que pasó?",
         "Sí, en casi todos los casos. La amnesia sugerida es un efecto temporal en "
         "personas sugestionables y se disipa. Despertar con un hueco en la vida es una "
         "convención del cine."),
    ],
}
ES["guides"]["is_it_safe"] = {
    "slug": "es-segura-la-autohipnosis",
    "nav": "¿Es segura?",
    "card": "Segura para la mayoría, con una lista corta de excepciones reales.",
    "title": "¿Es segura la autohipnosis? | Onira",
    "desc": "Los riesgos reales de la autohipnosis, quién debería evitarla y las situaciones "
            "en que conviene consultar a un médico antes: embarazo, epilepsia, niños y más.",
    "h1": "¿Es segura la autohipnosis?",
    "lede": "Para la mayoría, sí — y los riesgos reales son más sosos y más concretos que "
            "los que la gente teme.",
    "answer": "La autohipnosis es segura para la mayoría de adultos sanos. No puedes "
              "quedarte atrapado, perder el control ni ser obligado a hacer algo contra tu "
              "voluntad: eso son convenciones del cine. Las precauciones reales son más "
              "estrechas: no escuchar nunca al conducir o manejar maquinaria, tratarla como "
              "complemento y no como sustituto de un tratamiento prescrito, y consultar "
              "antes a un médico si vives con psicosis, un trastorno disociativo, trastorno "
              "bipolar o TEPT. En niños, epilepsia y embarazo la respuesta suele ser sí "
              "con supervisión: conviene preguntarlo en vez de suponerlo.",
    "sections": [
        ["Los riesgos que preocupan y lo que es cierto",
         ["Casi todos los miedos vienen de la ficción, así que conviene despejarlos "
          "antes de los reales:"],
         ["**Quedarse atrapado.** Imposible. Sin una voz que te guíe, el estado se "
          "desvanece o se convierte en sueño normal. El regreso deliberado a la alerta al "
          "final de una sesión es por comodidad, no un rescate.",
          "**Perder el control.** La sugestión necesita tu cooperación. Sigues consciente, "
          "lo recuerdas y rechazas lo que cruza tus límites — por eso los espectáculos "
          "piden voluntarios.",
          "**Ser reprogramado sin notarlo.** No se instala nada. Lo que cambia la "
          "repetición es un hábito de respuesta, despacio, y solo en una dirección hacia "
          "la que ya ibas.",
          "**Debilitar la mente.** No hay evidencia de que la relajación y la sugestión "
          "habituales dañen el juicio, la atención o la voluntad de nadie."]],
        ["Los riesgos que sí son reales",
         ["Son menos dramáticos y tienen más que ver con el contexto que con el estado "
          "en sí."],
         ["**Hacerla mientras haces otra cosa.** Nunca con auriculares al conducir, ir en "
          "bici, cocinar o cuidar a un niño. Es la forma más probable de hacerse daño y es "
          "totalmente evitable.",
          "**Usarla en lugar de un tratamiento.** Una sesión que alivia el dolor o la "
          "ansiedad puede tentar a saltarse una cita o bajar una dosis. Es la decisión que "
          "más cuidado merece y corresponde a tu médico.",
          "**Malestar inesperado.** Relajarse mucho puede dejar salir algo contenido — "
          "duelo, rabia, un recuerdo. En la mayoría pasa; si una sesión te deja peor de "
          "forma repetida, para y habla con alguien cualificado.",
          "**Memoria.** La sugestión hace el recuerdo menos fiable, no más. Todo lo que "
          "prometa recuperar hechos olvidados hace algo que la evidencia no respalda."]],
        ["Cuándo consultar antes a un médico",
         ["Ninguno es una prohibición absoluta y la mayoría de personas en estas "
          "situaciones usan herramientas de relajación sin problema. Son los casos en que "
          "un profesional que conoce tu historia debería opinar antes que una app."],
         ["**Psicosis o esquizofrenia** — no se recomienda relajación ni sugestión sin "
          "supervisión clínica.",
          "**Trastornos disociativos o TEPT** — la relajación profunda puede provocar "
          "disociación o recuerdos intrusivos. El trabajo con trauma corresponde a un "
          "clínico formado.",
          "**Trastorno bipolar** — en general bien cuando está estable; conviene hablarlo "
          "antes de usarla durante un episodio.",
          "**Epilepsia** — la relajación con audio no es un desencadenante conocido de "
          "crisis, pero los casos difieren lo bastante como para preguntárselo a tu "
          "neurólogo.",
          "**Embarazo** — suele estar bien, y la hipnosis para preparar el parto está "
          "bien establecida. Coméntalo en una cita en vez de adivinar.",
          "**Niños** — la autohipnosis puede ir bien a niños mayores con guía adulta. "
          "Onira está escrita para adultos y no está pensada para niños pequeños."]],
        ["¿Es segura para la ansiedad en concreto?",
         ["Para la ansiedad cotidiana, sí, y es de lo que mejor hace la relajación guiada "
          "— bajar la activación física que alimenta el pensamiento. La distinción "
          "importante es entre ansiedad cotidiana y trastorno de ansiedad: la primera es "
          "un objetivo razonable para una herramienta de relajación, la segunda lo es "
          "para un tratamiento, y usar la herramienta junto a ese tratamiento está bien.",
          "Una nota práctica: si escuchar al acostarte te despeja en vez de adormecerte, "
          "es habitual y no es una señal de alarma. Una sesión escrita para dormir "
          "termina distinto que una para calmarse."],
         []],
        ["Dónde encaja Onira",
         ["Onira escribe sesiones de autohipnosis en tu teléfono y las narra en voz alta, "
          "para el sueño, la ansiedad, la confianza, los hábitos y lo demás. Cada sesión "
          "termina devolviéndote a la plena alerta, y cada página de tema lleva la misma "
          "advertencia que esta guía: es una herramienta de relajación, no una terapia ni "
          "un consejo médico.",
          "Es gratis, puede funcionar sin conexión, y entonces nada de lo que escribes sale "
          "del dispositivo — lo que también significa que nadie perfila lo que te preocupaba."],
         []],
    ],
    "faq": [
        ("¿Puede la autohipnosis empeorar mi salud mental?",
         "Es poco probable en la mayoría y posible en condiciones concretas: psicosis, "
         "trastornos disociativos y trauma abordado de frente. Si vives con alguna, "
         "plantéaselo a tu clínico en vez de hacer el experimento."),
        ("¿Es seguro escuchar cada noche?",
         "Sí. El uso diario es lo que acumula el efecto y no se le conoce desventaja. El "
         "límite es práctico: una sesión que te deja mirando la pantalla es peor que el "
         "sueño que buscabas."),
        ("¿Puedo volverme adicto?",
         "No, en el sentido de dependencia. Es normal apegarse a una rutina que funciona, "
         "y no es un problema — salvo que sustituya un cuidado que de verdad necesitas."),
        ("¿Es segura para niños?",
         "Con guía adulta y material adecuado a la edad, a menudo sí; la relajación se "
         "usa con niños en entornos clínicos. Onira está escrita para adultos, así que no "
         "es la herramienta para un niño pequeño."),
        ("¿Qué hago si una sesión me altera?",
         "Termínala, abre los ojos y vuelve a la habitación: siempre es posible y nada te "
         "retiene. Si pasa más de una vez, tómalo como señal para trabajar con una "
         "persona en vez de una app."),
    ],
}
ES["guides"]["learn_self_hypnosis"] = {
    "slug": "aprender-autohipnosis",
    "nav": "Aprenderla",
    "card": "Qué practicar, en qué orden y cuánto tarda de verdad.",
    "title": "Autohipnosis para principiantes: cómo aprender | Onira",
    "desc": "Una forma realista de aprender autohipnosis por tu cuenta: qué practicar "
            "primero, cuánto tarda, qué se siente y cuándo parar.",
    "h1": "Autohipnosis para principiantes: cómo aprenderla",
    "lede": "Es una habilidad con un temario corto y unas primeras semanas lentas — este "
            "es el orden que funciona y lo que todos hacen mal.",
    "answer": "Puedes aprender autohipnosis por tu cuenta, y quienes lo logran siguen casi "
              "siempre el mismo orden: relajar el cuerpo a propósito, estrechar la atención "
              "sobre una sola cosa y darte una sugestión concreta repitiéndola cada noche "
              "durante dos o tres semanas. Espera un estado anodino — absorto, como con un "
              "buen libro, no inconsciente — y júzgalo por si el objetivo se mueve, no por "
              "lo profundo que se sintió. Una grabación guiada es la forma más fácil de "
              "empezar, porque leerte las instrucciones compite con la relajación.",
    "sections": [
        ["El orden que funciona",
         ["Las piezas son simples. Hacerlas en este orden evita que la primera semana "
          "parezca que no pasa nada."],
         ["**Preparar el entorno.** Un sitio sin interrupciones, el teléfono en silencio, "
          "tumbado o recostado. Decidir revisar algo a mitad es lo que acaba con la "
          "mayoría de los primeros intentos.",
          "**Relajarte a propósito, por etapas.** Manos, mandíbula, hombros, respiración "
          "— más larga al soltar que al tomar. Mucha gente se salta esto, y es lo que "
          "hace posible el resto.",
          "**Estrechar la atención.** Una cuenta lenta desde veinte, una sola imagen, la "
          "sensación de tu propia respiración. Una cosa, sostenida sin esfuerzo.",
          "**Dar una sola sugestión, en presente y en positivo.** No «no me dará pánico» "
          "sino «mi respiración sigue lenta y me mantengo firme». Ensáyala como una "
          "escena, con detalle, en vez de repetirla como una frase.",
          "**Volver a propósito.** Contar hacia arriba, abrir los ojos, estar plenamente "
          "alerta. Importa para el hábito, no para la seguridad."]],
        ["Qué se siente de verdad",
         ["Aquí es donde la mayoría concluye que no puede. Se espera algo dramático — un "
          "umbral, un clic, la sensación de hundirse. Lo real se parece más a estar "
          "absorto en una película: la habitación se aleja un poco, el tiempo se vuelve "
          "poco fiable, y podrías parar en cualquier momento pero no te apetece.",
          "Así que no sentir nada especial dice muy poco. Juzga las semanas por el "
          "objetivo: minutos para dormirte, si empezaste la tarea que evitabas, cómo fue "
          "una hora tensa. Si la cifra se mueve, funciona, se sintiera como se sintiera."],
         []],
        ["Cuánto tarda",
         ["Las primeras sesiones sirven para aprender la forma, no para obtener "
          "resultados. Es razonable esperar que relajarte sea notablemente más fácil en "
          "una semana, y que lo que busques de verdad tarde dos o tres semanas de práctica "
          "casi diaria en moverse.",
          "La respuesta también varía entre personas y es bastante estable en la vida — "
          "más o menos una de cada cuatro responde con fuerza, y otra proporción apenas "
          "responde. Si tres o cuatro intentos honestos no hacen nada, lo razonable es "
          "concluir que no es tu herramienta, no que debas esforzarte más."],
         []],
        ["¿Se puede aprender con un libro o por tu cuenta?",
         ["Por tu cuenta, sí — es de las pocas cosas de este campo que de verdad no "
          "necesita un profesional. Con un libro, en parte: los libros sirven para "
          "entender lo que haces y guían mal en directo, porque leerte las instrucciones "
          "es lo contrario de estrechar la atención.",
          "Ese es el argumento práctico a favor de una grabación. Algo distinto sostiene "
          "la estructura y el ritmo mientras tú haces lo único que no se delega, que es "
          "dejar que funcione. Una vez familiar la forma, hacerlo sin ayuda resulta mucho "
          "más fácil."],
         []],
        ["Aprender autohipnosis no es aprender a hipnotizar",
         ["Conviene separarlo, porque las búsquedas se mezclan. Hipnotizar a otra persona "
          "es una actuación y una habilidad interpersonal, con consentimiento y ajuste que "
          "aprender, y se enseña en cursos. La autohipnosis es una rutina privada dirigida "
          "a uno de tus propios problemas.",
          "Ser bueno en la segunda dice casi nada de la primera, y al revés."],
         []],
        ["Dónde encaja Onira",
         ["Onira escribe la sesión por ti y la narra en voz alta: eliges un tema y, si "
          "quieres, escribes una frase sobre lo que pasa de verdad. Así desaparecen las "
          "dos dificultades de los principiantes — sostener la estructura y encontrar las "
          "palabras de una sugestión que encaje con tu situación.",
          "Es gratis, puede funcionar sin conexión, y entonces nada de lo que escribes sale del teléfono. "
          "Si más adelante prefieres hacer las sesiones mentalmente sin ella, es un buen "
          "resultado y la app habrá cumplido."],
         []],
    ],
    "faq": [
        ("¿Cuánto debe durar una sesión?",
         "De quince a treinta minutos sirve para casi todo. Más corto funciona cuando ya "
         "dominas la habilidad; mucho más largo suele añadir solo somnolencia, que está "
         "bien si el objetivo era dormir y se desperdicia si no."),
        ("¿Qué hora del día es mejor?",
         "La que te permita no ser interrumpido, con una salvedad: las sesiones que no "
         "buscan dormir terminan devolviéndote a la alerta, así que la hora de acostarse no "
         "siempre es la mejor."),
        ("¿Necesito escribir mi propio guion?",
         "No, y escribir uno mientras intentas relajarte es la trampa clásica del "
         "principiante. Empieza con algo que te narre y escribe el tuyo después si te "
         "apetece."),
        ("¿Puedo aprender si mi mente no para nunca?",
         "Es el punto de partida normal, no una descalificación. La relajación física por "
         "etapas existe justo porque una mente acelerada no se estrecha a voluntad — "
         "primero va el cuerpo y la mente lo sigue."),
        ("¿Es lo mismo la autohipnosis que la meditación?",
         "Parecidas, pero con otra orientación. La meditación entrena una relación general "
         "con la atención; la autohipnosis dirige esa atención hacia un objetivo "
         "concreto. La práctica se solapa, la intención no."),
    ],
}

FR["themes"]["habits"] = {
    "slug": "habitudes-nerveuses",
    "nav": "Habitudes nerveuses",
    "card": "Interrompre le rongement d'ongles ou la mâchoire serrée avant qu'ils démarrent.",
    "title": "Auto-hypnose pour les habitudes nerveuses | Onira",
    "desc": "Auto-hypnose guidée contre les ongles rongés, les dents serrées et la mâchoire "
            "contractée, écrite sur votre téléphone autour de votre déclencheur. Gratuite.",
    "h1": "Auto-hypnose pour les habitudes nerveuses",
    "lede": "Une séance pour les habitudes qui tournent sans vous — ronger, serrer, gratter — "
            "visant l'instant juste avant qu'elles commencent.",
    "why_title": "Pourquoi l'hypnose aide contre une habitude nerveuse",
    "why": [
        "Ces habitudes ne sont pas des décisions. Quand vous les remarquez, la main est déjà "
        "à la bouche et la mâchoire serrée depuis une heure. La volonté arrive trop tard pour "
        "servir d'outil, ce qui explique que décider d'arrêter marche si rarement seul.",
        "Une séance travaille sur l'espace avant l'habitude — la tension qui la précède et le "
        "signal qui la déclenche. Répéter une autre réponse au même signal, dans un état "
        "détendu, est la façon de donner autre chose à faire à la partie automatique.",
    ],
    "works_on": [
        "La montée de tension : épaules, mâchoire et mains relâchées avant que l'habitude ait une raison de démarrer.",
        "La conscience du signal — remarquer l'instant du geste, le seul moment où l'on peut agir.",
        "Une action de remplacement répétée jusqu'à devenir aussi automatique que celle qu'elle remplace.",
        "Votre propre déclencheur, si vous le saisissez : réunions, conduite, écrans, une heure précise.",
    ],
    "expect": "Les séances durent environ 15 à 30 minutes et se terminent par un retour à "
              "l'état d'alerte complet. Les habitudes répondent à la répétition plutôt qu'à "
              "l'intensité : une séance enregistrée rejouée chaque jour vaut mieux qu'une "
              "longue séance occasionnelle.",
    "faq": [
        ("Est-ce utile contre le grincement des dents la nuit ?",
         "Cela peut aider pour la contraction diurne qui l'alimente. Le bruxisme nocturne "
         "relève du dentiste — émail usé et douleurs de mâchoire demandent un avis, et une "
         "gouttière fait souvent plus qu'une séance de relaxation."),
        ("Combien de temps avant qu'une habitude change ?",
         "Plus qu'une séance. Ce sont des automatismes construits sur des années, et l'attente "
         "réaliste est une diminution progressive avec un usage quotidien, pas un interrupteur."),
        ("Se gratter la peau ou s'arracher les cheveux, est-ce pareil ?",
         "Cela peut être plus qu'une habitude nerveuse, et lorsque cela cause une vraie "
         "détresse ou des lésions, il faut en parler à un clinicien. Onira est un outil de "
         "relaxation, pas un traitement pour cela."),
    ],
}
FR["themes"]["learning"] = {
    "slug": "memoire-et-apprentissage",
    "nav": "Mémoire",
    "card": "Entrer dans l'état où réviser fait vraiment effet.",
    "title": "Auto-hypnose pour la mémoire et les révisions | Onira",
    "desc": "Auto-hypnose guidée pour réviser, retenir et apprendre une langue, écrite sur votre "
            "téléphone autour de ce que vous apprenez. Gratuite, privée, même hors ligne.",
    "h1": "Auto-hypnose pour la mémoire et l'apprentissage",
    "lede": "Une séance pour l'état dont l'apprentissage a besoin — une attention calme et sans "
            "distraction — écrite autour de l'examen, de la langue ou du cours devant vous.",
    "why_title": "Pourquoi l'hypnose aide à réviser",
    "why": [
        "La plupart des problèmes de révision ne sont pas des problèmes de mémoire. Ce sont des "
        "problèmes d'état : la moitié de l'attention est sur l'échéance, le téléphone ou la "
        "façon dont tout cela se passe mal. Ce qui s'encode dans cet état est mince, d'où une "
        "heure de révision anxieuse qui ne laisse presque rien.",
        "Une séance guidée baisse d'abord le bruit, puis place la matière dans le calme qui "
        "reste. Le rappel est répété comme il servira vraiment — le mot qui arrive en "
        "conversation, la réponse qui arrive dans la salle d'examen — pour que l'entraînement "
        "ressemble au moment.",
    ],
    "works_on": [
        "L'agitation qui fait s'effondrer une séance de travail en dix minutes de défilement.",
        "Le rappel le jour de l'examen : répéter la récupération dans le calme plutôt que relire seulement.",
        "L'apprentissage d'une langue — s'entendre la parler sans la gêne.",
        "Une matière précise, si vous la saisissez : une date d'examen, une liste de vocabulaire, une soutenance.",
    ],
    "expect": "Les séances durent environ 15 à 30 minutes et se terminent par un retour à "
              "l'état d'alerte complet — elles servent avant de réviser, pas à la place. Une "
              "séance enregistrée peut être rejouée avant chaque bloc de révision.",
    "faq": [
        ("Cela me fera-t-il apprendre en dormant ?",
         "Non. L'apprentissage pendant le sommeil n'est pas ce que l'hypnose offre, et Onira "
         "ne le prétend pas. Une séance peut vous mettre dans un état où l'étude volontaire "
         "marche mieux — il faut tout de même étudier."),
        ("Peut-elle m'aider à retrouver un oubli ?",
         "Elle peut aider au rappel ordinaire — un nom, une liste, où l'on a posé quelque chose. "
         "L'hypnose n'est pas un moyen fiable de retrouver des souvenirs lointains ou "
         "pénibles, et Onira n'est pas écrite pour cela."),
        ("Est-ce utile pour apprendre une langue ?",
         "Oui — surtout pour la moitié confiance. Les séances répètent le fait de parler sans "
         "hésiter, ce qui bloque d'ordinaire une langue qu'on connaît déjà en partie."),
    ],
}
ES["themes"]["motivation"] = {
    "slug": "motivacion-y-energia",
    "nav": "Motivación",
    "card": "Empezar lo que llevas una semana rondando.",
    "title": "Autohipnosis para la motivación y la energía | Onira",
    "desc": "Autohipnosis guiada contra la procrastinación y la falta de energía, escrita en tu "
            "teléfono alrededor de la tarea que evitas. Gratis y privada, sin conexión.",
    "h1": "Autohipnosis para la motivación y la energía",
    "lede": "Una sesión sobre empezar — los diez minutos previos a la tarea, donde la "
            "motivación se gana o se pierde — escrita alrededor de lo que sigues aplazando.",
    "why_title": "Por qué la hipnosis ayuda contra la procrastinación",
    "why": [
        "Procrastinar casi nunca es pereza. Suele ser evitar una sensación ligada a la tarea: "
        "será aburrida, dejará ver que vas retrasado, no saldrá lo bastante bien. La tarea se "
        "aplaza porque la sensación se aplaza, y esa sensación crece cada hora que espera.",
        "Una sesión trata la sensación en vez de sermonearte sobre la tarea. En un estado "
        "sereno se ensaya el comienzo con detalle: sentarte, abrir el archivo, la primera "
        "acción pequeña. Una vez ensayado, empezar deja de ser lo difícil.",
    ],
    "works_on": [
        "El bloqueo antes de empezar, ensayado como una secuencia que ya has recorrido.",
        "La energía plana y pesada de la tarde, tratada como tensión y no como falta de voluntad.",
        "La idea de todo o nada de que una tarea debe salir perfecta o no empezarse.",
        "Una tarea concreta, si la escribes: la declaración de impuestos, el gimnasio, el mensaje pendiente.",
    ],
    "expect": "Las sesiones duran unos 15 a 30 minutos y terminan devolviéndote a la plena "
              "alerta, a propósito — es un tema para usar antes de la tarea, no al acostarte. "
              "Mucha gente graba una y la repite como ritual de inicio del día.",
    "faq": [
        ("¿Una sesión me hará productivo?",
         "No, y cualquier herramienta que lo prometa exagera. Lo que una sesión hace con "
         "fiabilidad es bajar una vez la resistencia a empezar; repetirlo es lo que cambia "
         "un hábito."),
        ("¿La hipnosis arregla la falta de energía?",
         "La relajación puede ayudar cuando la energía baja es en realidad tensión o mal "
         "sueño. El cansancio persistente es primero una cuestión médica: mejor plantearla "
         "a un médico que a una app."),
        ("¿Sirve para motivarme a hacer ejercicio?",
         "Sí. Ensayar el comienzo — ponerte las zapatillas, salir de casa — funciona mejor "
         "que ensayar el entrenamiento, y así está escrita la sesión."),
    ],
}
ES["themes"]["habits"] = {
    "slug": "habitos-nerviosos",
    "nav": "Hábitos nerviosos",
    "card": "Interrumpir el morderse las uñas o apretar la mandíbula antes de que arranque.",
    "title": "Autohipnosis para hábitos nerviosos | Onira",
    "desc": "Autohipnosis guiada para morderse las uñas, apretar los dientes y la mandíbula, "
            "escrita en tu teléfono alrededor de tu desencadenante. Privada, gratis.",
    "h1": "Autohipnosis para hábitos nerviosos",
    "lede": "Una sesión para los hábitos que funcionan sin ti — morder, apretar, rascar — "
            "dirigida al momento justo antes de que empiecen.",
    "why_title": "Por qué la hipnosis ayuda con un hábito nervioso",
    "why": [
        "Estos hábitos no son decisiones. Cuando los notas, la mano ya está en la boca y la "
        "mandíbula lleva una hora tensa. La fuerza de voluntad llega tarde para servir de "
        "herramienta, y por eso decidir parar rara vez funciona por sí solo.",
        "Una sesión trabaja el hueco previo al hábito: la tensión que lo precede y la señal "
        "que lo dispara. Ensayar otra respuesta a la misma señal, en un estado relajado, es "
        "la forma de darle algo distinto que hacer a la parte automática.",
    ],
    "works_on": [
        "La acumulación de tensión: hombros, mandíbula y manos sueltos antes de que el hábito tenga motivo para empezar.",
        "Darte cuenta de la señal: el instante de llevar la mano, el único momento en que puedes actuar.",
        "Una acción sustituta ensayada hasta ser tan automática como la que reemplaza.",
        "Tu propio desencadenante, si lo escribes: reuniones, conducir, pantallas, una hora del día.",
    ],
    "expect": "Las sesiones duran unos 15 a 30 minutos y terminan devolviéndote a la plena "
              "alerta. Los hábitos responden a la repetición más que a la intensidad: una "
              "sesión grabada y repetida cada día rinde más que una larga de vez en cuando.",
    "faq": [
        ("¿Sirve para el rechinar de dientes por la noche?",
         "Puede ayudar con el apretar diurno que lo alimenta. El bruxismo nocturno es cosa "
         "del dentista: el esmalte desgastado y el dolor de mandíbula necesitan valoración, "
         "y una férula suele hacer más que cualquier sesión de relajación."),
        ("¿Cuánto tarda en cambiar un hábito?",
         "Más de una sesión. Son automatismos construidos durante años, y lo realista es "
         "una reducción gradual con uso diario, no un interruptor."),
        ("¿Es lo mismo arrancarse la piel o el pelo?",
         "Puede ser más que un hábito nervioso, y cuando causa angustia real o daño conviene "
         "llevarlo a un clínico. Onira es una herramienta de relajación, no un tratamiento "
         "para eso."),
    ],
}

# Engineering write-up, English only: the page the dev.to / Hashnode copies point
# their canonical at, and the one to link from Show HN / r/LocalLLaMA threads.
EN["guides"]["on_device_ai"] = {
    "slug": "running-an-llm-on-a-phone",
    "nav": "Running an LLM on a phone",
    "card": "How Onira writes a session on the phone itself, with the measurements.",
    "title": "Running an LLM on an Android Phone: What We Measured | Onira",
    "desc": "How Onira runs a fine-tuned Gemma 4 E2B with llama.cpp on Android: memory, "
            "mmap, threads, weight repacking and token bans, with numbers from real phones.",
    "h1": "Running an LLM on an Android phone: memory is the whole problem",
    "lede": "Onira writes a self-hypnosis session on the phone with a 2-billion-parameter "
            "model. Speed turned out to be the easy part.",
    "answer": "A 2B model quantized to 4 bits runs on a mid-range Android phone with about "
              "5 GB of RAM, but only if the weights stay file-backed. Onira uses llama.cpp "
              "with the GGUF memory-mapped, generates one 300-500 word block per call while "
              "the previous block is narrated, and unloads the model as soon as the last "
              "block is written. On a 6 GB Galaxy S20 FE that means about 1.6 GB resident "
              "while generating, 0.31 GB of it anonymous, and 111 MB once the model is gone.",
    "sections": [
        ["The first runtime did not fit",
         ["The first version ran stock Gemma 4 E2B through LiteRT-LM on the CPU. That runtime "
          "maps the 2.6 GB model file only while loading it, copies the weights into the native "
          "heap, then unmaps the file. Anonymous memory cannot be dropped by the kernel, only "
          "swapped to zram.",
          "Measured with /proc/<pid>/smaps every two seconds: on a Pixel 7 (7.6 GB RAM), mid "
          "generation, about 6 GB PSS, zram 100 % full and kswapd at 72 % CPU. Generation slowed "
          "to a crawl and the low-memory killer took the app as soon as it left the foreground. "
          "On a 6 GB Galaxy S20 FE it never got that far: killed mid-load, in the foreground, "
          "three runs out of three. A warm weight cache changed nothing."],
         []],
        ["What fixed it: keep the weights file-backed",
         ["The current engine is llama.cpp with a Q4_K_M GGUF, over a small JNI bridge. The "
          "settings that mattered, each measured on a phone rather than assumed:"],
         ["mmap stays on. With it off, the weights become 1.7 GB of memory the kernel can never "
          "reclaim, which is the LiteRT situation again.",
          "The large per-layer embedding table is read lazily: same speed, 676 MB fewer file "
          "pages resident, nine times less swap.",
          "Weight repacking (a second, anonymous copy of the weights laid out for faster ARM "
          "kernels) costs 1.13 GB. On the 6 GB phone: 5.0 words/s repacked with 1.29 GB "
          "anonymous, 3.8 words/s without it at 0.32 GB. So it is only switched on from 7 GB "
          "of RAM; below that a block takes about 40 seconds longer, hidden behind narration.",
          "Threads: the performance cores minus one. More is slower: 8 threads ran at a third "
          "of the speed of 3, and 4 threads gave 8.8 tokens/s against 10.7 for 3. Pinning "
          "threads to cores did not help (within 4 %).",
          "On unload, the allocator is purged explicitly. Without it about 1.2 GB of freed model "
          "memory stayed in the process: 1,280 MB resident after closing the model, 74 MB with "
          "the purge."]],
        ["Generate in blocks, narrate while generating",
         ["A session is 30 to 40 minutes of narration, several thousand words. Asking a 2B "
          "model for all of it in one call takes too long before anything plays, so the "
          "script is an ordered list of blocks: a pre-written induction, then deepening, "
          "metaphor, suggestions and anchoring, generated one by one, then a pre-written "
          "return to alertness.",
          "Because the opening is pre-written, narration starts as soon as the model is "
          "loaded. Block N+1 generates while block N is read aloud; on the S20 FE a body "
          "block arrives about every 100 seconds, faster than it takes to narrate. A block "
          "that fails or takes more than five minutes is replaced by a short pre-written "
          "bridge, so the listener is never left in silence.",
          "Each block is a single-turn prompt with the KV cache cleared, not a growing "
          "conversation. The model was fine-tuned on single-turn prompts, and in a simulated "
          "four-block session the accumulated conversation produced 6.3 duplicated sentences "
          "against 0.9 for single-turn. It also keeps the context at 2,048 tokens instead of "
          "10,000.",
          "And the model is closed the moment the last block is written: the remaining half "
          "hour of narration, exactly when people lock their phone, runs with nothing loaded."],
         []],
        ["Budget by duration, not by words",
         ["An early version sized the script by word count. Narration speed and the pause "
          "between phrases are listener settings, and together they swing the real length "
          "by more than three times: some people got 90-minute sessions. The plan is now "
          "built from a target duration, converted to words at the listener's own speed "
          "and pause setting, minus the exact length of the pre-written parts."],
         []],
        ["Rules a small model will not follow on its own",
         ["Some listeners ask for no breathing cues (tightness in the throat when told to "
          "watch their breath) or have limited mobility. Written as prompt rules alone, the "
          "model broke them in roughly 10 to 40 % of restricted prompts. The fix was to ban "
          "the tokens themselves with a logit bias in the llama.cpp sampler: zero violations "
          "on a 120-prompt held-out set. The banned ids belong to the model's vocabulary, so "
          "the list is regenerated whenever the model file changes.",
          "Lower sampling temperatures made repetition loops more frequent, not less, so "
          "Onira samples like Gemma does: temperature 1.0, top-k 64, top-p 0.95, no "
          "repetition penalty.",
          "Safety does not rest on the model either. A deterministic check in English, "
          "French and Spanish runs on what the listener types before anything is generated, "
          "and a 2B model is treated as a second layer, never the first."],
         []],
        ["The model is public",
         ["The fine-tune, hypnos-e2b-enfres, is Gemma 4 E2B trained on the exact prompts the "
          "app sends and pruned to English, French and Spanish (a 58,488-token vocabulary). "
          "It is published under Apache-2.0 on Hugging Face as oytaub/hypnos-e2b-enfres-GGUF, "
          "with the training and evaluation details in its model card.",
          "Phones that cannot run it, or anyone who prefers, can choose Onira Cloud, where the same kind of session is "
          "written on Onira's own server and never stored. On a phone that can, nothing typed "
          "or generated leaves the device and the app works in airplane mode."],
         []],
    ],
    "faq": [
        ("How much RAM does an on-device LLM need on Android?",
         "For a 2B model at 4-bit quantization with memory-mapped weights, about 5 GB of total "
         "RAM is enough in our measurements. Runtimes that copy the weights into the heap need "
         "far more: the same class of model was killed by the system on a 6 GB phone."),
        ("Why llama.cpp rather than LiteRT-LM?",
         "Mostly memory: llama.cpp can keep the weights file-backed through mmap, which the "
         "kernel can drop and reload, while the LiteRT-LM CPU backend copies them into "
         "anonymous memory. The single-turn prompting and token bans were also easier to "
         "control there."),
        ("How fast is it?",
         "On a Galaxy S20 FE, 3.8 to 5.0 words per second depending on weight repacking, and a "
         "300-500 word block about every 100 seconds, which stays ahead of narration."),
        ("Can I use the model myself?",
         "Yes. It is on Hugging Face under Apache-2.0, as a GGUF file for llama.cpp."),
    ],
}
GUIDES.append("on_device_ai")

# Portuguese (Brazil) and German (mindease#57): generated from reviewed drafts, see tools/make_ptde.py.
from content_ptde import PT, DE  # noqa: E402

# ------------------------------------------------------- phones, comparisons ----
#
# "Everything stays on your phone" is only true when the phone can run the model, so
# that promise always carries its condition, and the condition links here (the
# owner's rule, 2026-11-22). The comparison pages (FR and ES first, where no
# competitor publishes one) are written by Onira and say so; every fact about another
# app comes from that app's own site or store listing, with the date it was checked.
# Re-check those facts before touching the date.
GUIDES += ["phones", "best_ai_apps", "vs_hypnothera", "vs_inthemoment", "vs_hypnova"]

COMPARED_ON = {"en": "December 1, 2026", "fr": "1er décembre 2026", "es": "1 de diciembre de 2026"}

EN["ui"]["updated_label"] = "Updated"
FR["ui"]["updated_label"] = "Mis à jour le"
ES["ui"]["updated_label"] = "Actualizado el"
PT["ui"]["updated_label"] = "Atualizado em"
DE["ui"]["updated_label"] = "Aktualisiert am"

# ------------------------------------------------------------------ home FAQ ----

EN["home"]["faq"] = [
    ("Is Onira free?",
     "Yes. Personalized and ready-made sessions are free, with no credits to count and no "
     "subscription to take: one ad plays while a personalized session is prepared, and a "
     "one-time purchase removes it."),
    ("Do I need an account?",
     "No. There is no sign-up, no email and no login: you open the app and start a session."),
    ("Does Onira work offline?",
     "Yes, [if your phone can run the model](/guides/which-phones-can-run-onira-offline/) "
     "(about 6 GB of RAM or more): after a one-time download, sessions are written and "
     "narrated on the phone, in airplane mode if you like. On other phones, Onira Cloud "
     "writes the session, only if you agree."),
    ("Is it hypnotherapy or a medical treatment?",
     "No. Onira is a relaxation and self-hypnosis tool. It does not replace a doctor, a "
     "therapist or emergency services."),
    ("Which languages does Onira speak?",
     "English, French, Spanish, Brazilian Portuguese and German, each with its own narration voice made for hypnosis."),
]

FR["home"]["faq"] = [
    ("Onira est-elle gratuite ?",
     "Oui. Les séances personnalisées et les séances prêtes à écouter sont gratuites, sans "
     "crédits à compter ni abonnement à prendre : une publicité passe pendant la préparation "
     "d'une séance personnalisée, et un achat unique la retire."),
    ("Faut-il créer un compte ?",
     "Non. Pas d'inscription, pas d'adresse e-mail, pas de mot de passe : on ouvre l'appli et "
     "on lance une séance."),
    ("Onira fonctionne-t-elle hors ligne ?",
     "Oui, [si le téléphone le permet](/fr/guides/telephones-compatibles-hors-ligne/) (environ "
     "6 Go de RAM ou plus) : après un téléchargement unique, les séances sont écrites et lues "
     "sur le téléphone, en mode avion si vous voulez. Sur les autres téléphones, Onira Cloud "
     "écrit la séance, seulement si vous l'acceptez."),
    ("Est-ce un traitement médical ?",
     "Non. Onira est un outil de relaxation et d'auto-hypnose. Elle ne remplace ni un médecin, "
     "ni un psychologue, ni les services d'urgence."),
    ("En quelles langues ?",
     "Français, anglais, espagnol, portugais du Brésil et allemand, chacune avec sa propre voix, faite pour l'hypnose."),
]

ES["home"]["faq"] = [
    ("¿Onira es gratis?",
     "Sí. Las sesiones personalizadas y las sesiones listas para escuchar son gratis, sin "
     "créditos que contar ni suscripción que contratar: se muestra un anuncio mientras se "
     "prepara una sesión personalizada, y una compra única lo quita."),
    ("¿Hace falta crear una cuenta?",
     "No. Sin registro, sin correo y sin contraseña: abres la app y empiezas una sesión."),
    ("¿Onira funciona sin conexión?",
     "Sí, [si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/) "
     "(unos 6 GB de RAM o más): tras una descarga única, las sesiones se escriben y se narran "
     "en el teléfono, en modo avión si quieres. En otros teléfonos, Onira Cloud escribe la "
     "sesión, solo si lo aceptas."),
    ("¿Es un tratamiento médico?",
     "No. Onira es una herramienta de relajación y autohipnosis. No sustituye a un médico, a "
     "un psicólogo ni a los servicios de emergencia."),
    ("¿En qué idiomas?",
     "Español, inglés, francés, portugués de Brasil y alemán, cada uno con su propia voz, hecha para la hipnosis."),
]

# ------------------------------------------------------------- phones guide ----

EN["guides"]["phones"] = {
    "slug": "which-phones-can-run-onira-offline",
    "nav": "Compatible phones",
    "card": "Which phones write your sessions offline, and what happens on the others.",
    "title": "Which Phones Can Run Onira Offline? | Onira",
    "desc": "Onira writes sessions on the phone, offline, when it has about 6 GB of RAM. "
            "How to check yours, and what Onira Cloud does on other phones.",
    "h1": "Which phones can run Onira offline?",
    "lede": "Onira can write every session on your phone itself, with no connection and "
            "nothing sent anywhere. That takes a reasonably powerful phone: here is which "
            "ones, how to tell, and what happens on the others.",
    "answer": "An Android phone with about 6 GB of memory (RAM) or more, and roughly 2 GB of "
              "free storage for a one-time download of the AI model (1.7 GB). On those "
              "phones the session is written on the device, in airplane mode if you like, and "
              "what you type never leaves it. On lighter phones Onira offers Onira Cloud: the "
              "session is written on Onira's own server, only if you agree, and the text is "
              "not kept.",
    "sections": [
        ("Why memory matters more than speed",
         ["The model that writes your session has to sit in the phone's memory while it "
          "works. On a 6 GB phone it takes about 1.6 GB while writing and is unloaded as soon "
          "as the last part is written, so the session then plays with the memory free again. "
          "Below that, Android would start closing apps, Onira included, in the middle of a "
          "session.",
          "Onira checks the phone's memory itself; there is nothing to configure. It was "
          "tested on a 6 GB Samsung Galaxy S20 FE, an older mid-range phone, which writes a "
          "full session comfortably. The engineering details are in [how we run an AI model "
          "on a phone](/guides/running-an-llm-on-a-phone/)."],
         []),
        ("How to check your phone",
         ["You can look it up, or simply let Onira decide."],
         ["Open Settings, then About phone: the amount of RAM is listed there (on some brands "
          "under Device specifications or Hardware).",
          "6 GB or more: Onira can write your sessions on the phone, offline.",
          "4 GB or less: ready-made sessions work as usual, and personalized ones go through "
          "Onira Cloud, after you agree.",
          "Not sure? Start a personalized session: if the phone cannot run the model, Onira "
          "tells you and offers Onira Cloud instead."]),
        ("What happens the first time",
         ["The first time you start a personalized session, Onira asks once whether to use "
          "Onira Cloud. Choose “Keep it on my phone” and the model downloads (1.7 GB, "
          "best on Wi-Fi), then every session is written on the device. Choose “Use the "
          "cloud” and the session starts at once without the download. You can change "
          "your mind later in Settings.",
          "Ready-made sessions never send anything and work on every phone."],
         []),
        ("Onira Cloud, on the other phones",
         ["What is sent: the theme, the app language and the words you typed, over an "
          "encrypted connection to Onira's own server, which writes the session and sends it "
          "back. The text is not stored and there is no account. A short video ad pays for "
          "each cloud session. Details are in the [privacy policy](/privacy/)."],
         []),
    ],
    "faq": [
        ("My phone has 4 GB of RAM. Can I use Onira?",
         "Yes. Ready-made sessions work as on any phone, and personalized sessions are "
         "written by Onira Cloud, if you agree to it."),
        ("Do I need an internet connection?",
         "Once, to download the model and the narration voice. After that, on a compatible "
         "phone, sessions are written and narrated offline."),
        ("How much space does it take?",
         "About 1.7 GB for the model and 80 MB for the narration voice of your language."),
        ("Is there an iPhone version?",
         "Not yet: Onira is an Android app."),
    ],
}

FR["guides"]["phones"] = {
    "slug": "telephones-compatibles-hors-ligne",
    "nav": "Téléphones compatibles",
    "card": "Sur quels téléphones Onira écrit vos séances hors ligne, et ce qui se passe sur les autres.",
    "title": "Onira hors ligne : quels téléphones compatibles ? | Onira",
    "desc": "Onira écrit vos séances sur le téléphone, hors ligne, s'il a environ 6 Go de "
            "RAM. Comment le vérifier, et ce que fait Onira Cloud sur les autres.",
    "h1": "Sur quels téléphones Onira fonctionne-t-elle hors ligne ?",
    "lede": "Onira peut écrire chaque séance directement sur votre téléphone, sans connexion "
            "et sans rien envoyer. Cela demande un téléphone assez puissant : voici lesquels, "
            "comment le savoir, et ce qui se passe sur les autres.",
    "answer": "Il faut un téléphone Android avec environ 6 Go de mémoire vive (RAM) ou plus, "
              "et à peu près 2 Go d'espace libre pour télécharger une seule fois le modèle "
              "d'IA (1,7 Go). Sur ces téléphones, la séance est écrite sur l'appareil, en mode "
              "avion si vous voulez, et ce que vous tapez ne le quitte jamais. Sur les "
              "téléphones plus modestes, Onira propose Onira Cloud : la séance est écrite sur "
              "le serveur d'Onira, seulement si vous l'acceptez, et le texte n'est pas conservé.",
    "sections": [
        ("Pourquoi la mémoire compte plus que la vitesse",
         ["Le modèle qui écrit votre séance doit tenir dans la mémoire du téléphone pendant "
          "qu'il travaille. Sur un téléphone de 6 Go, il occupe environ 1,6 Go pendant "
          "l'écriture, puis il est déchargé dès que la dernière partie est écrite : la séance "
          "se poursuit avec la mémoire libérée. En dessous, Android commencerait à fermer des "
          "applis, Onira comprise, au milieu d'une séance.",
          "Onira vérifie elle-même la mémoire du téléphone, il n'y a rien à régler. Elle a été "
          "testée sur un Samsung Galaxy S20 FE de 6 Go, un milieu de gamme déjà ancien, qui "
          "écrit une séance complète sans difficulté. Les détails techniques sont dans "
          "[notre article sur l'IA embarquée](/guides/running-an-llm-on-a-phone/) (en anglais)."],
         []),
        ("Comment vérifier votre téléphone",
         ["Vous pouvez regarder vous-même, ou laisser Onira décider."],
         ["Ouvrez Paramètres, puis À propos du téléphone : la quantité de RAM y figure (selon "
          "les marques, sous Caractéristiques ou Informations sur le matériel).",
          "6 Go ou plus : Onira peut écrire vos séances sur le téléphone, hors ligne.",
          "4 Go ou moins : les séances prêtes à écouter marchent normalement, et les séances "
          "personnalisées passent par Onira Cloud, avec votre accord.",
          "Pas sûr ? Lancez une séance personnalisée : si le téléphone ne peut pas faire "
          "tourner le modèle, Onira vous le dit et vous propose Onira Cloud."]),
        ("Ce qui se passe la première fois",
         ["À la première séance personnalisée, Onira vous demande une fois s'il faut utiliser "
          "Onira Cloud. Choisissez « Garder sur mon téléphone » et le modèle se télécharge "
          "(1,7 Go, de préférence en Wi-Fi), puis chaque séance est écrite sur l'appareil. "
          "Choisissez « Utiliser le cloud » et la séance démarre tout de suite, sans "
          "téléchargement. Vous pouvez changer d'avis plus tard dans les Réglages.",
          "Les séances prêtes à écouter n'envoient jamais rien et marchent sur tous les "
          "téléphones."],
         []),
        ("Onira Cloud, sur les autres téléphones",
         ["Ce qui est envoyé : le thème, la langue de l'appli et les mots que vous avez "
          "écrits, par une connexion chiffrée, au serveur d'Onira, qui écrit la séance et la "
          "renvoie. Le texte n'est pas conservé et il n'y a pas de compte. Une courte vidéo "
          "publicitaire paie chaque séance dans le cloud. Le détail est dans la "
          "[politique de confidentialité](/privacy/) (en anglais)."],
         []),
    ],
    "faq": [
        ("Mon téléphone a 4 Go de RAM, puis-je utiliser Onira ?",
         "Oui. Les séances prêtes à écouter marchent comme sur n'importe quel téléphone, et "
         "les séances personnalisées sont écrites par Onira Cloud, si vous l'acceptez."),
        ("Faut-il une connexion internet ?",
         "Une fois, pour télécharger le modèle et la voix. Ensuite, sur un téléphone "
         "compatible, les séances sont écrites et lues hors ligne."),
        ("Combien de place cela prend-il ?",
         "Environ 1,7 Go pour le modèle et 80 Mo pour la voix de votre langue."),
        ("Existe-t-il une version iPhone ?",
         "Pas encore : Onira est une appli Android."),
    ],
}

ES["guides"]["phones"] = {
    "slug": "telefonos-compatibles-sin-conexion",
    "nav": "Teléfonos compatibles",
    "card": "En qué teléfonos Onira escribe tus sesiones sin conexión, y qué pasa en los demás.",
    "title": "Onira sin conexión: ¿qué teléfonos son compatibles? | Onira",
    "desc": "Onira escribe tus sesiones en el teléfono, sin conexión, si tiene unos 6 GB de "
            "RAM. Cómo comprobarlo y qué hace Onira Cloud en los demás.",
    "h1": "¿En qué teléfonos funciona Onira sin conexión?",
    "lede": "Onira puede escribir cada sesión en tu propio teléfono, sin conexión y sin enviar "
            "nada. Para eso hace falta un teléfono con cierta potencia: aquí tienes cuáles, "
            "cómo saberlo y qué pasa en los demás.",
    "answer": "Hace falta un teléfono Android con unos 6 GB de memoria (RAM) o más, y unos 2 GB "
              "libres para descargar una sola vez el modelo de IA (1,7 GB). En esos teléfonos "
              "la sesión se escribe en el dispositivo, en modo avión si quieres, y lo que "
              "escribes nunca sale de él. En teléfonos más modestos, Onira ofrece Onira Cloud: "
              "la sesión se escribe en el servidor de Onira, solo si lo aceptas, y el texto no "
              "se guarda.",
    "sections": [
        ("Por qué importa más la memoria que la velocidad",
         ["El modelo que escribe tu sesión tiene que caber en la memoria del teléfono mientras "
          "trabaja. En un teléfono de 6 GB ocupa unos 1,6 GB durante la escritura y se descarga "
          "en cuanto termina la última parte, así que la sesión sigue con la memoria libre. Por "
          "debajo, Android empezaría a cerrar apps, Onira incluida, en mitad de una sesión.",
          "Onira comprueba la memoria del teléfono por sí misma, no hay nada que configurar. Se "
          "probó en un Samsung Galaxy S20 FE de 6 GB, una gama media ya antigua, que escribe una "
          "sesión completa sin problema. Los detalles técnicos están en "
          "[nuestro artículo sobre IA en el teléfono](/guides/running-an-llm-on-a-phone/) (en inglés)."],
         []),
        ("Cómo comprobar tu teléfono",
         ["Puedes mirarlo tú, o dejar que Onira decida."],
         ["Abre Ajustes y luego Información del teléfono: ahí aparece la RAM (según la marca, "
          "en Especificaciones o Información del hardware).",
          "6 GB o más: Onira puede escribir tus sesiones en el teléfono, sin conexión.",
          "4 GB o menos: las sesiones listas para escuchar funcionan con normalidad, y las "
          "personalizadas pasan por Onira Cloud, con tu permiso.",
          "¿No estás seguro? Empieza una sesión personalizada: si el teléfono no puede con el "
          "modelo, Onira te lo dice y te ofrece Onira Cloud."]),
        ("Qué pasa la primera vez",
         ["En la primera sesión personalizada, Onira te pregunta una vez si quieres usar Onira "
          "Cloud. Elige «Mantenerlo en mi teléfono» y el modelo se descarga (1,7 GB, mejor con "
          "wifi); después cada sesión se escribe en el dispositivo. Elige «Usar la nube» y la "
          "sesión empieza enseguida, sin descarga. Puedes cambiar de opinión más tarde en "
          "Ajustes.",
          "Las sesiones listas para escuchar nunca envían nada y funcionan en todos los "
          "teléfonos."],
         []),
        ("Onira Cloud, en los demás teléfonos",
         ["Lo que se envía: el tema, el idioma de la app y las palabras que escribiste, por una "
          "conexión cifrada, al servidor de Onira, que escribe la sesión y la devuelve. El texto "
          "no se guarda y no hay cuenta. Un breve vídeo publicitario paga cada sesión en la "
          "nube. Los detalles están en la [política de privacidad](/privacy/) (en inglés)."],
         []),
    ],
    "faq": [
        ("Mi teléfono tiene 4 GB de RAM, ¿puedo usar Onira?",
         "Sí. Las sesiones listas para escuchar funcionan como en cualquier teléfono, y las "
         "personalizadas las escribe Onira Cloud, si lo aceptas."),
        ("¿Hace falta conexión a internet?",
         "Una vez, para descargar el modelo y la voz. Después, en un teléfono compatible, las "
         "sesiones se escriben y se narran sin conexión."),
        ("¿Cuánto espacio ocupa?",
         "Unos 1,7 GB el modelo y 80 MB la voz de tu idioma."),
        ("¿Hay versión para iPhone?",
         "Todavía no: Onira es una app para Android."),
    ],
}

# -------------------------------------------------------- comparison pages ----
#
# Facts checked on 2026-11-22, re-checked on 2026-12-01, on each publisher's own pages:
#   Hypnothera  hypnothera.ai (home, /pricing, /best/free-hypnosis-apps), App Store listing
#   InTheMoment inthemoment.app (home: plans and FAQ)
#   Hypnova     hypnova.ai (/llms.txt, /pricing)
# Prices are the ones those pages show in US dollars or pounds; store prices vary by country.

FR["guides"]["best_ai_apps"] = {
    "slug": "meilleures-applis-hypnose-ia",
    "nav": "Applis d'hypnose IA comparées",
    "card": "Onira, Hypnothera, InTheMoment et Hypnova : gratuité, compte, hors ligne, langues.",
    "title": "Applis d'hypnose IA : le comparatif 2026 | Onira",
    "desc": "Onira, Hypnothera, InTheMoment et Hypnova comparées : gratuité, compte, hors "
            "ligne, Android, langues et prix, vérifiés sur leurs sites.",
    "h1": "Applis d'hypnose IA : le comparatif 2026",
    "lede": "Quatre applis écrivent une séance d'hypnose à partir de ce que vous leur dites. "
            "Elles ne se ressemblent pas pour autant : ce qui est gratuit, le compte, l'endroit "
            "où la séance est écrite et les langues changent tout. Cette page est publiée par "
            "Onira ; les informations sur les autres applis viennent de leurs propres sites.",
    "answer": "Si vous voulez rester sans compte ni crédits, et que rien ne quitte le téléphone, "
              "Onira est la seule des quatre à écrire la séance sur l'appareil, "
              "[si le téléphone le permet](/fr/guides/telephones-compatibles-hors-ligne/). Si "
              "vous êtes sur iPhone, ou si vous voulez beaucoup de voix et de langues, "
              "Hypnothera et InTheMoment en proposent davantage, avec un compte et une "
              "gratuité limitée. Hypnova se distingue par sa bibliothèque de plus de 300 "
              "séances prêtes, gratuites.",
    "table": {
        "headers": ["", "Gratuit", "Compte", "Où la séance est écrite", "Hors ligne",
                    "Plateformes", "Langues", "Payant"],
        "rows": [
            ["Onira", "Séances personnalisées sans crédits ni limite, une pub pendant la préparation",
             "Aucun", "Sur le téléphone [s'il le permet](/fr/guides/telephones-compatibles-hors-ligne/), sinon Onira Cloud avec votre accord",
             "Oui, écriture comprise, sur un téléphone compatible", "Android",
             "Français, anglais, espagnol, portugais, allemand", "Achat unique pour retirer la pub ; Onira Cloud : une pub par séance ou abonnement facultatif"],
            ["Hypnothera", "25 crédits puis recharge à 15 par semaine (1 crédit ≈ 1 min d'audio), séances rapides de 30 s à 5 min",
             "Oui (un essai de 5 min sans compte)", "Sur leurs serveurs",
             "Téléchargement des séances avec un abonnement", "iOS, Android, web",
             "14 langues", "6,99 $/semaine, 19,99 $/mois ou 99,99 $/an (pour les nouveaux abonnés à partir du 2 décembre 2026 : 29,99 $/mois et 199,99 $/an)"],
            ["InTheMoment", "2 nouvelles séances par jour, 20 min maximum, gardées 60 jours",
             "Oui", "Sur leurs serveurs", "Téléchargement des séances avec Pro",
             "iOS, Android, web", "18 langues avec Pro", "Pro : 14,99 £/mois"],
            ["Hypnova", "Plus de 300 séances prêtes ; 60 crédits à l'inscription pour les séances personnalisées",
             "Oui, pour les crédits", "Sur leurs serveurs", "Non précisé",
             "iOS, Android, web", "Non précisé", "Pro : 12,99 $/mois ou 99,99 $/an"],
        ],
        "caption": "Vérifié le 1er décembre 2026 sur les sites de Hypnothera, InTheMoment et "
                   "Hypnova. Les prix en boutique varient selon le pays.",
    },
    "sections": [
        ("Comment nous avons comparé",
         ["Nous avons retenu les applis qui écrivent une séance à partir de vos propres mots, "
          "et non celles qui proposent seulement des enregistrements. Pour chacune, nous avons "
          "noté ce que leur site annonce : ce qui est gratuit et pour combien de temps, s'il "
          "faut un compte, où le texte est écrit, ce qui marche hors ligne, les plateformes, "
          "les langues et les prix. Nous éditons Onira : lisez ce tableau en le sachant, et "
          "vérifiez les prix au moment de vous abonner, ils changent souvent."],
         []),
        ("Si la confidentialité compte le plus",
         ["Hypnothera, InTheMoment et Hypnova écrivent la séance sur leurs serveurs, ce qui "
          "suppose d'envoyer ce que vous décrivez et, en général, de créer un compte. Onira "
          "écrit la séance sur le téléphone quand il a environ 6 Go de RAM : ce que vous tapez "
          "ne le quitte pas, et elle marche en mode avion. Sur un téléphone plus modeste, "
          "Onira Cloud prend le relais, seulement si vous l'acceptez, sans compte et sans "
          "conserver le texte."],
         []),
        ("Si vous voulez beaucoup de séances gratuites",
         ["La gratuité prend des formes différentes. Hypnothera compte en crédits, environ une "
          "minute d'audio par crédit, avec une recharge chaque semaine. InTheMoment autorise "
          "deux nouvelles séances par jour. Hypnova offre une grande bibliothèque prête et des "
          "crédits pour personnaliser. Onira ne compte rien : chaque séance personnalisée "
          "coûte une publicité."],
         []),
        ("Si vous êtes sur iPhone ou voulez choisir parmi beaucoup de voix",
         ["Onira n'existe que sur Android et propose une voix par langue, faite pour "
          "l'hypnose. Hypnothera annonce plus de 100 voix et 14 langues, InTheMoment 18 "
          "langues avec Pro et la possibilité de modifier le script ; tous deux sont aussi "
          "sur iPhone et sur le web."],
         []),
        ("Comparer deux à deux",
         ["Le détail de chaque comparaison : [Onira ou Hypnothera](/fr/guides/onira-ou-hypnothera/), "
          "[Onira ou InTheMoment](/fr/guides/onira-ou-inthemoment/), "
          "[Onira ou Hypnova](/fr/guides/onira-ou-hypnova/)."],
         []),
    ],
    "faq": [
        ("Quelle appli d'hypnose IA est vraiment gratuite ?",
         "Toutes ont une part gratuite, mais limitée différemment : crédits chez Hypnothera et "
         "Hypnova, deux séances par jour chez InTheMoment. Onira n'a ni crédits ni limite : "
         "une publicité par séance personnalisée, qu'un achat unique retire."),
        ("Une appli d'hypnose IA peut-elle marcher sans internet ?",
         "Onira peut écrire et lire la séance sans connexion, sur un téléphone d'environ 6 Go "
         "de RAM. Les autres écrivent la séance en ligne ; certaines permettent ensuite de "
         "télécharger l'audio avec un abonnement."),
        ("Faut-il un compte pour ces applis ?",
         "Pour Hypnothera, InTheMoment et Hypnova, oui, au moins pour utiliser les crédits ou "
         "les séances gratuites du jour. Onira n'a pas de compte."),
        ("L'hypnose par une IA remplace-t-elle un thérapeute ?",
         "Non. Ces applis sont des outils de relaxation et d'auto-hypnose. En cas de trouble "
         "anxieux, de dépression, de douleur persistante ou de dépendance, parlez-en à un "
         "médecin."),
    ],
}

ES["guides"]["best_ai_apps"] = {
    "slug": "mejores-apps-hipnosis-ia",
    "nav": "Apps de hipnosis con IA comparadas",
    "card": "Onira, Hypnothera, InTheMoment e Hypnova: qué es gratis, cuenta, sin conexión, idiomas.",
    "title": "Apps de hipnosis con IA: comparativa 2026 | Onira",
    "desc": "Onira, Hypnothera, InTheMoment e Hypnova comparadas: qué es gratis, si piden "
            "cuenta, sin conexión, Android, idiomas y precios, comprobados en sus webs.",
    "h1": "Apps de hipnosis con IA: comparativa 2026",
    "lede": "Cuatro apps escriben una sesión de hipnosis a partir de lo que les cuentas. No por "
            "eso se parecen: lo que es gratis, la cuenta, dónde se escribe la sesión y los "
            "idiomas lo cambian todo. Esta página la publica Onira; los datos de las demás apps "
            "vienen de sus propias webs.",
    "answer": "Si quieres seguir sin cuenta ni créditos, y que nada salga del teléfono, Onira es "
              "la única de las cuatro que escribe la sesión en el dispositivo, "
              "[si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/). Si "
              "usas iPhone, o quieres muchas voces e idiomas, Hypnothera e InTheMoment ofrecen "
              "más, con cuenta y una parte gratuita limitada. Hypnova destaca por su biblioteca "
              "de más de 300 sesiones listas, gratis.",
    "table": {
        "headers": ["", "Gratis", "Cuenta", "Dónde se escribe la sesión", "Sin conexión",
                    "Plataformas", "Idiomas", "De pago"],
        "rows": [
            ["Onira", "Sesiones personalizadas sin créditos ni límite, un anuncio mientras se prepara",
             "Ninguna", "En el teléfono [si lo permite](/es/guias/telefonos-compatibles-sin-conexion/); si no, Onira Cloud con tu permiso",
             "Sí, escritura incluida, en un teléfono compatible", "Android",
             "Español, inglés, francés, portugués, alemán", "Compra única para quitar los anuncios; Onira Cloud: un anuncio por sesión o suscripción opcional"],
            ["Hypnothera", "25 créditos y recarga a 15 cada semana (1 crédito ≈ 1 min de audio), sesiones rápidas de 30 s a 5 min",
             "Sí (una prueba de 5 min sin cuenta)", "En sus servidores",
             "Descarga de sesiones con suscripción", "iOS, Android, web",
             "14 idiomas", "6,99 $/semana, 19,99 $/mes o 99,99 $/año (para nuevos suscriptores desde el 2 de diciembre de 2026: 29,99 $/mes y 199,99 $/año)"],
            ["InTheMoment", "2 sesiones nuevas al día, 20 min como máximo, guardadas 60 días",
             "Sí", "En sus servidores", "Descarga de sesiones con Pro",
             "iOS, Android, web", "18 idiomas con Pro", "Pro: 14,99 £/mes"],
            ["Hypnova", "Más de 300 sesiones listas; 60 créditos al registrarte para sesiones personalizadas",
             "Sí, para los créditos", "En sus servidores", "No indicado",
             "iOS, Android, web", "No indicado", "Pro: 12,99 $/mes o 99,99 $/año"],
        ],
        "caption": "Comprobado el 1 de diciembre de 2026 en las webs de Hypnothera, InTheMoment "
                   "e Hypnova. Los precios en las tiendas cambian según el país.",
    },
    "sections": [
        ("Cómo las comparamos",
         ["Elegimos las apps que escriben una sesión a partir de tus propias palabras, no las "
          "que solo ofrecen grabaciones. De cada una anotamos lo que anuncia su web: qué es "
          "gratis y durante cuánto tiempo, si hace falta cuenta, dónde se escribe el texto, qué "
          "funciona sin conexión, plataformas, idiomas y precios. Nosotros hacemos Onira: lee "
          "esta tabla sabiéndolo, y comprueba los precios cuando vayas a suscribirte, cambian a "
          "menudo."],
         []),
        ("Si lo que más te importa es la privacidad",
         ["Hypnothera, InTheMoment e Hypnova escriben la sesión en sus servidores, lo que "
          "supone enviar lo que describes y, por lo general, crear una cuenta. Onira escribe la "
          "sesión en el teléfono cuando tiene unos 6 GB de RAM: lo que escribes no sale de él, "
          "y funciona en modo avión. En un teléfono más modesto, Onira Cloud toma el relevo, "
          "solo si lo aceptas, sin cuenta y sin guardar el texto."],
         []),
        ("Si quieres muchas sesiones gratis",
         ["Lo gratuito toma formas distintas. Hypnothera cuenta en créditos, más o menos un "
          "minuto de audio por crédito, con una recarga semanal. InTheMoment permite dos "
          "sesiones nuevas al día. Hypnova ofrece una gran biblioteca lista y créditos para "
          "personalizar. Onira no cuenta nada: cada sesión personalizada cuesta un anuncio."],
         []),
        ("Si usas iPhone o quieres elegir entre muchas voces",
         ["Onira solo está en Android y tiene una voz por idioma, hecha para la hipnosis. "
          "Hypnothera anuncia más de 100 voces y 14 idiomas, InTheMoment 18 idiomas con Pro y "
          "la opción de editar el guion; las dos están también en iPhone y en la web."],
         []),
        ("Comparar de dos en dos",
         ["El detalle de cada comparación: [Onira o Hypnothera](/es/guias/onira-o-hypnothera/), "
          "[Onira o InTheMoment](/es/guias/onira-o-inthemoment/), "
          "[Onira o Hypnova](/es/guias/onira-o-hypnova/)."],
         []),
    ],
    "faq": [
        ("¿Qué app de hipnosis con IA es realmente gratis?",
         "Todas tienen una parte gratuita, pero con límites distintos: créditos en Hypnothera "
         "e Hypnova, dos sesiones al día en InTheMoment. Onira no tiene créditos ni límite: un "
         "anuncio por sesión personalizada, que una compra única quita."),
        ("¿Una app de hipnosis con IA puede funcionar sin internet?",
         "Onira puede escribir y narrar la sesión sin conexión, en un teléfono de unos 6 GB de "
         "RAM. Las demás escriben la sesión en línea; algunas permiten luego descargar el "
         "audio con una suscripción."),
        ("¿Hace falta cuenta en estas apps?",
         "En Hypnothera, InTheMoment e Hypnova, sí, al menos para usar los créditos o las "
         "sesiones gratis del día. Onira no tiene cuenta."),
        ("¿La hipnosis con IA sustituye a un terapeuta?",
         "No. Estas apps son herramientas de relajación y autohipnosis. Ante un trastorno de "
         "ansiedad, una depresión, un dolor persistente o una adicción, habla con un médico."),
    ],
}


def _transpose(table):
    """Criteria as rows, apps as columns: five narrow columns fit the page, eight did not."""
    apps = [r[0] for r in table["rows"]]
    crit = table["headers"][1:]
    table["headers"] = [""] + apps
    table["rows"] = [[c] + [r[i + 1] for r in table["rows"]] for i, c in enumerate(crit)]


_transpose(FR["guides"]["best_ai_apps"]["table"])
_transpose(ES["guides"]["best_ai_apps"]["table"])

VS_LABELS = {
    "en": dict(lang=EN, phones="/guides/which-phones-can-run-onira-offline/",
               best="/guides/best-ai-hypnosis-apps/",
               nav="Onira vs %s", title="Onira vs %s: Which AI Hypnosis App? | Onira",
               h1="Onira vs %s: which one to choose?",
               caption="Checked on %s on the %s website. Page published by Onira.",
               onira_if="Choose Onira if…", rival_if="Choose %s if…", others="The other apps",
               others_text="Hypnothera, InTheMoment and Hypnova side by side: [the full comparison](%s)."),
    "fr": dict(lang=FR, phones="/fr/guides/telephones-compatibles-hors-ligne/",
               best="/fr/guides/meilleures-applis-hypnose-ia/",
               nav="Onira ou %s", title="Onira ou %s : quelle appli d'hypnose IA ? | Onira",
               h1="Onira ou %s : laquelle choisir ?",
               caption="Vérifié le %s sur le site de %s. Page publiée par Onira.",
               onira_if="Choisir Onira si…", rival_if="Choisir %s si…", others="Les autres applis",
               others_text="Hypnothera, InTheMoment et Hypnova côte à côte : [le comparatif complet](%s)."),
    "es": dict(lang=ES, phones="/es/guias/telefonos-compatibles-sin-conexion/",
               best="/es/guias/mejores-apps-hipnosis-ia/",
               nav="Onira o %s", title="Onira o %s: ¿qué app de hipnosis con IA? | Onira",
               h1="Onira o %s: ¿cuál elegir?",
               caption="Comprobado el %s en la web de %s. Página publicada por Onira.",
               onira_if="Elige Onira si…", rival_if="Elige %s si…", others="Las demás apps",
               others_text="Hypnothera, InTheMoment e Hypnova lado a lado: [la comparativa completa](%s)."),
}


def _vs(lc, key, rival, slug, facts):
    """One "Onira or <rival>" page per rival, same shape in every language."""
    L = VS_LABELS[lc]
    rows = [[h, o, r] for h, o, r in zip(facts["rows_" + lc], facts["onira_" + lc], facts["rival_" + lc])]
    L["lang"]["guides"][key] = {
        "slug": slug,
        "nav": L["nav"] % rival,
        "card": facts["card_" + lc],
        "title": L["title"] % rival,
        "desc": facts["desc_" + lc],
        "h1": L["h1"] % rival,
        "lede": facts["lede_" + lc],
        "answer": facts["answer_" + lc].replace("@PHONES@", L["phones"]),
        "table": {
            "headers": ["", "Onira", rival],
            "rows": rows,
            "caption": L["caption"] % (COMPARED_ON[lc], rival),
        },
        "sections": [
            (L["onira_if"], [], facts["onira_if_" + lc]),
            (L["rival_if"] % rival, [], facts["rival_if_" + lc]),
            (L["others"], [L["others_text"] % L["best"]], []),
        ],
        "faq": facts["faq_" + lc],
    }


ROWS_FR = ["Gratuit", "Compte", "Où la séance est écrite", "Hors ligne", "Plateformes", "Langues", "Payant"]
ROWS_ES = ["Gratis", "Cuenta", "Dónde se escribe la sesión", "Sin conexión", "Plataformas", "Idiomas", "De pago"]
ONIRA_FR = ["Séances personnalisées sans crédits ni limite, une pub pendant la préparation", "Aucun",
            "Sur le téléphone [s'il le permet](/fr/guides/telephones-compatibles-hors-ligne/), sinon Onira Cloud avec votre accord",
            "Oui, écriture comprise, sur un téléphone compatible", "Android", "Français, anglais, espagnol, portugais, allemand",
            "Achat unique pour retirer la pub ; Onira Cloud : une pub par séance ou abonnement facultatif"]
ONIRA_ES = ["Sesiones personalizadas sin créditos ni límite, un anuncio mientras se prepara", "Ninguna",
            "En el teléfono [si lo permite](/es/guias/telefonos-compatibles-sin-conexion/); si no, Onira Cloud con tu permiso",
            "Sí, escritura incluida, en un teléfono compatible", "Android", "Español, inglés, francés, portugués, alemán",
            "Compra única para quitar los anuncios; Onira Cloud: un anuncio por sesión o suscripción opcional"]
COMMON = {"rows_fr": ROWS_FR, "rows_es": ROWS_ES, "onira_fr": ONIRA_FR, "onira_es": ONIRA_ES}

VS = {
    "vs_hypnothera": ("Hypnothera", "onira-ou-hypnothera", "onira-o-hypnothera", dict(COMMON,
        rival_fr=["25 crédits puis recharge à 15 par semaine (1 crédit ≈ 1 min d'audio), séances rapides de 30 s à 5 min",
                  "Oui (un essai de 5 min sans compte)", "Sur leurs serveurs",
                  "Téléchargement des séances avec un abonnement", "iOS, Android, web",
                  "14 langues, plus de 100 voix", "6,99 $/semaine, 19,99 $/mois ou 99,99 $/an (pour les nouveaux abonnés à partir du 2 décembre 2026 : 29,99 $/mois et 199,99 $/an)"],
        rival_es=["25 créditos y recarga a 15 cada semana (1 crédito ≈ 1 min de audio), sesiones rápidas de 30 s a 5 min",
                  "Sí (una prueba de 5 min sin cuenta)", "En sus servidores",
                  "Descarga de sesiones con suscripción", "iOS, Android, web",
                  "14 idiomas, más de 100 voces", "6,99 $/semana, 19,99 $/mes o 99,99 $/año (para nuevos suscriptores desde el 2 de diciembre de 2026: 29,99 $/mes y 199,99 $/año)"],
        card_fr="Crédits ou pas de crédits, compte ou pas de compte : les différences, vérifiées.",
        card_es="Créditos o no, cuenta o no: las diferencias, comprobadas.",
        desc_fr="Onira ou Hypnothera : gratuité, compte, hors ligne, voix, langues et prix "
                "comparés, à partir du site de Hypnothera. Pour choisir selon ce qui compte.",
        desc_es="Onira o Hypnothera: qué es gratis, cuenta, sin conexión, voces, idiomas y "
                "precios comparados con la web de Hypnothera. Para elegir según lo que importa.",
        lede_fr="Les deux écrivent une séance d'hypnose à partir de vos mots et la lisent à voix "
                "haute. Hypnothera mise sur le choix (voix, langues, durées, web et iPhone) ; "
                "Onira sur la simplicité et la confidentialité, sans compte ni crédits.",
        lede_es="Las dos escriben una sesión de hipnosis a partir de tus palabras y la narran en "
                "voz alta. Hypnothera apuesta por la variedad (voces, idiomas, duraciones, web e "
                "iPhone); Onira por la sencillez y la privacidad, sin cuenta ni créditos.",
        answer_fr="Prenez Onira si vous êtes sur Android et voulez des séances sans compte ni "
                  "crédits, écrites sur le téléphone [s'il le permet](@PHONES@). Prenez "
                  "Hypnothera si vous êtes sur iPhone, voulez choisir parmi plus de 100 voix et "
                  "14 langues, ou des séances très longues, et que les crédits ne vous gênent pas.",
        answer_es="Elige Onira si usas Android y quieres sesiones sin cuenta ni créditos, "
                  "escritas en el teléfono [si lo permite](@PHONES@). Elige Hypnothera si usas "
                  "iPhone, quieres elegir entre más de 100 voces y 14 idiomas, o sesiones muy "
                  "largas, y no te importan los créditos.",
        onira_if_fr=["Vous ne voulez ni compte, ni adresse e-mail, ni crédits à surveiller.",
                     "Vous voulez que ce que vous écrivez reste sur le téléphone, ou utiliser l'appli en mode avion.",
                     "Vous écoutez dans l'une des cinq langues d'Onira, sur Android."],
        onira_if_es=["No quieres cuenta, ni correo, ni créditos que vigilar.",
                     "Quieres que lo que escribes se quede en el teléfono, o usar la app en modo avión.",
                     "Escuchas en uno de los cinco idiomas de Onira, en Android."],
        rival_if_fr=["Vous êtes sur iPhone ou voulez écouter depuis un navigateur.",
                     "Vous voulez choisir la voix parmi beaucoup, ou une autre langue que les cinq d'Onira.",
                     "Vous voulez des séances très longues ou modifier le script vous-même."],
        rival_if_es=["Usas iPhone o quieres escuchar desde el navegador.",
                     "Quieres elegir la voz entre muchas, o un idioma distinto de los cinco de Onira.",
                     "Quieres sesiones muy largas o editar el guion tú mismo."],
        faq_fr=[("Hypnothera est-elle gratuite ?",
                 "En partie : un compte gratuit reçoit 25 crédits, puis une recharge à 15 crédits "
                 "par semaine (environ une minute d'audio par crédit), et des séances rapides de "
                 "30 secondes à 5 minutes, d'après son site au 1er décembre 2026."),
                ("Faut-il un compte pour Onira ?",
                 "Non, ni pour les séances personnalisées ni pour les séances prêtes à écouter.")],
        faq_es=[("¿Hypnothera es gratis?",
                 "En parte: una cuenta gratuita recibe 25 créditos, luego una recarga a 15 "
                 "créditos por semana (más o menos un minuto de audio por crédito), y sesiones "
                 "rápidas de 30 segundos a 5 minutos, según su web a 1 de diciembre de 2026."),
                ("¿Hace falta cuenta para Onira?",
                 "No, ni para las sesiones personalizadas ni para las listas para escuchar.")])),
    "vs_inthemoment": ("InTheMoment", "onira-ou-inthemoment", "onira-o-inthemoment", dict(COMMON,
        rival_fr=["2 nouvelles séances par jour, 20 min maximum, gardées 60 jours", "Oui",
                  "Sur leurs serveurs", "Téléchargement des séances avec Pro", "iOS, Android, web",
                  "18 langues avec Pro", "Pro : 14,99 £/mois (5 séances par jour, jusqu'à 45 min)"],
        rival_es=["2 sesiones nuevas al día, 20 min como máximo, guardadas 60 días", "Sí",
                  "En sus servidores", "Descarga de sesiones con Pro", "iOS, Android, web",
                  "18 idiomas con Pro", "Pro: 14,99 £/mes (5 sesiones al día, hasta 45 min)"],
        card_fr="Deux séances par jour ou sans limite, en ligne ou sur le téléphone : la comparaison.",
        card_es="Dos sesiones al día o sin límite, en línea o en el teléfono: la comparación.",
        desc_fr="Onira ou InTheMoment : séances gratuites, compte, hors ligne, langues et prix "
                "comparés à partir du site d'InTheMoment. Pour choisir l'appli qui vous va.",
        desc_es="Onira o InTheMoment: sesiones gratis, cuenta, sin conexión, idiomas y precios "
                "comparados con la web de InTheMoment. Para elegir la app que te va.",
        lede_fr="Les deux écrivent une séance à partir de ce que vous décrivez. InTheMoment "
                "mélange méditation et hypnose et se souvient de vos retours ; Onira se consacre "
                "à l'auto-hypnose, sans compte, avec une IA qui peut tourner sur le téléphone.",
        lede_es="Las dos escriben una sesión a partir de lo que describes. InTheMoment mezcla "
                "meditación e hipnosis y recuerda tus valoraciones; Onira se dedica a la "
                "autohipnosis, sin cuenta, con una IA que puede funcionar en el teléfono.",
        answer_fr="Prenez Onira si vous voulez des séances sans compte et sans limite par jour, "
                  "écrites sur le téléphone [s'il le permet](@PHONES@). Prenez InTheMoment si "
                  "vous voulez aussi de la méditation, modifier le script ou d'autres langues "
                  "que les cinq d'Onira, avec un compte.",
        answer_es="Elige Onira si quieres sesiones sin cuenta y sin límite diario, escritas en el "
                  "teléfono [si lo permite](@PHONES@). Elige InTheMoment si también quieres "
                  "meditación, editar el guion u otros idiomas además de los cinco de Onira, "
                  "con una cuenta.",
        onira_if_fr=["Deux séances par jour ne vous suffisent pas, ou vous ne voulez pas compter.",
                     "Vous ne voulez pas créer de compte.",
                     "Vous voulez que ce que vous écrivez reste sur le téléphone."],
        onira_if_es=["Dos sesiones al día no te bastan, o no quieres contar.",
                     "No quieres crear una cuenta.",
                     "Quieres que lo que escribes se quede en el teléfono."],
        rival_if_fr=["Vous voulez alterner méditation et hypnose dans la même appli.",
                     "Vous voulez relire et modifier le script avant de l'écouter (avec Pro).",
                     "Vous êtes sur iPhone ou écoutez depuis un navigateur."],
        rival_if_es=["Quieres alternar meditación e hipnosis en la misma app.",
                     "Quieres leer y editar el guion antes de escucharlo (con Pro).",
                     "Usas iPhone o escuchas desde el navegador."],
        faq_fr=[("InTheMoment est-elle gratuite ?",
                 "En partie : la formule gratuite permet de créer deux nouvelles séances par "
                 "jour, de 20 minutes au plus, gardées 60 jours, d'après son site au 1er décembre 2026."),
                ("Onira limite-t-elle le nombre de séances ?",
                 "Non. Chaque séance personnalisée est précédée d'une publicité, qu'un achat "
                 "unique retire ; il n'y a ni crédits ni plafond par jour.")],
        faq_es=[("¿InTheMoment es gratis?",
                 "En parte: el plan gratuito permite crear dos sesiones nuevas al día, de 20 "
                 "minutos como máximo, guardadas 60 días, según su web a 1 de diciembre de 2026."),
                ("¿Onira limita el número de sesiones?",
                 "No. Cada sesión personalizada va precedida de un anuncio, que una compra única "
                 "quita; no hay créditos ni tope diario.")])),
    "vs_hypnova": ("Hypnova", "onira-ou-hypnova", "onira-o-hypnova", dict(COMMON,
        rival_fr=["Plus de 300 séances prêtes ; 60 crédits à l'inscription pour les séances personnalisées",
                  "Oui, pour les crédits", "Sur leurs serveurs", "Non précisé", "iOS, Android, web",
                  "Non précisé", "Pro : 12,99 $/mois (240 crédits) ou 99,99 $/an"],
        rival_es=["Más de 300 sesiones listas; 60 créditos al registrarte para sesiones personalizadas",
                  "Sí, para los créditos", "En sus servidores", "No indicado", "iOS, Android, web",
                  "No indicado", "Pro: 12,99 $/mes (240 créditos) o 99,99 $/año"],
        card_fr="Une grande bibliothèque à crédits ou des séances écrites sans compter : la comparaison.",
        card_es="Una gran biblioteca con créditos o sesiones escritas sin contar: la comparación.",
        desc_fr="Onira ou Hypnova : bibliothèque, crédits, compte, hors ligne et prix comparés "
                "à partir du site d'Hypnova. Pour choisir selon votre façon d'écouter.",
        desc_es="Onira o Hypnova: biblioteca, créditos, cuenta, sin conexión y precios "
                "comparados con la web de Hypnova. Para elegir según cómo escuchas.",
        lede_fr="Hypnova offre plus de 300 séances prêtes et des crédits pour en faire écrire "
                "de nouvelles ; Onira écrit chaque séance pour vous, sans crédits ni compte, avec "
                "une IA qui peut tourner sur le téléphone.",
        lede_es="Hypnova ofrece más de 300 sesiones listas y créditos para que te escriba otras "
                "nuevas; Onira escribe cada sesión para ti, sin créditos ni cuenta, con una IA "
                "que puede funcionar en el teléfono.",
        answer_fr="Prenez Hypnova si vous aimez piocher dans une grande bibliothèque de séances "
                  "prêtes, sur iPhone ou Android. Prenez Onira si vous voulez surtout des "
                  "séances écrites pour votre situation, sans crédits ni compte, et écrites sur "
                  "le téléphone [s'il le permet](@PHONES@).",
        answer_es="Elige Hypnova si te gusta escoger en una gran biblioteca de sesiones listas, "
                  "en iPhone o Android. Elige Onira si quieres sobre todo sesiones escritas para "
                  "tu situación, sin créditos ni cuenta, y escritas en el teléfono "
                  "[si lo permite](@PHONES@).",
        onira_if_fr=["Vous voulez surtout des séances personnalisées, sans surveiller un solde de crédits.",
                     "Vous ne voulez pas créer de compte.",
                     "Vous voulez que ce que vous écrivez reste sur le téléphone."],
        onira_if_es=["Quieres sobre todo sesiones personalizadas, sin vigilar un saldo de créditos.",
                     "No quieres crear una cuenta.",
                     "Quieres que lo que escribes se quede en el teléfono."],
        rival_if_fr=["Vous voulez une grande bibliothèque de séances prêtes, gratuites.",
                     "Vous êtes sur iPhone ou écoutez depuis un navigateur.",
                     "Quelques séances personnalisées par mois vous suffisent."],
        rival_if_es=["Quieres una gran biblioteca de sesiones listas, gratis.",
                     "Usas iPhone o escuchas desde el navegador.",
                     "Te bastan unas pocas sesiones personalizadas al mes."],
        faq_fr=[("Hypnova est-elle gratuite ?",
                 "Ses plus de 300 séances prêtes sont gratuites. Les séances personnalisées "
                 "utilisent des crédits, comptés à la minute d'audio : 60 à l'inscription, "
                 "240 par mois avec Pro, d'après son site au 1er décembre 2026."),
                ("Onira a-t-elle des séances prêtes ?",
                 "Oui, pour chaque thème, à écouter sans rien envoyer ; mais son principe reste "
                 "d'écrire la séance à partir de ce que vous dites.")],
        faq_es=[("¿Hypnova es gratis?",
                 "Sus más de 300 sesiones listas son gratis. Las sesiones personalizadas usan "
                 "créditos, contados por minuto de audio: 60 al registrarte, 240 al mes con Pro, "
                 "según su web a 1 de diciembre de 2026."),
                ("¿Onira tiene sesiones listas?",
                 "Sí, para cada tema, para escuchar sin enviar nada; pero su idea es escribir la "
                 "sesión a partir de lo que cuentas.")])),
}

# English (added 2026-11-23): same facts, same checked date.
ROWS_EN = ["Free", "Account", "Where the session is written", "Offline", "Platforms", "Languages", "Paid"]
ONIRA_EN = ["Personalized sessions with no credits and no limit, one ad while each is prepared", "None",
            "On the phone [if it can run the model](/guides/which-phones-can-run-onira-offline/), otherwise Onira Cloud with your consent",
            "Yes, writing included, on a compatible phone", "Android", "English, French, Spanish, Portuguese, German",
            "One-time purchase removes ads; Onira Cloud: one ad per session or an optional subscription"]
COMMON.update(rows_en=ROWS_EN, onira_en=ONIRA_EN)
for _v in VS.values():
    _v[3].update(rows_en=ROWS_EN, onira_en=ONIRA_EN)

VS["vs_hypnothera"][3].update(
    rival_en=["25 credits, then topped up to 15 each week (1 credit ≈ 1 min of audio); quick sessions of 30 s to 5 min",
              "Yes (a 5-min trial without one)", "On their servers",
              "Session downloads with a subscription", "iOS, Android, web",
              "14 languages, 100+ voices", "$6.99/week, $19.99/month or $99.99/year (for new subscribers from December 2, 2026: $29.99/month and $199.99/year)"],
    card_en="Credits or no credits, an account or none: the differences, checked.",
    desc_en="Onira vs Hypnothera: free tier, account, offline use, voices, languages and "
            "prices compared from Hypnothera's own site, to choose by what matters to you.",
    lede_en="Both write a hypnosis session from your own words and read it aloud. Hypnothera "
            "bets on choice (voices, languages, lengths, web and iPhone); Onira on simplicity "
            "and privacy, with no account and no credits.",
    answer_en="Choose Onira if you are on Android and want sessions with no account and no "
              "credits, written on the phone [if it can run the model](@PHONES@). Choose "
              "Hypnothera if you are on iPhone, want to pick from 100+ voices and 14 languages, "
              "or very long sessions, and don't mind credits.",
    onira_if_en=["You want no account, no email address and no credits to watch.",
                 "You want what you type to stay on the phone, or to use the app in airplane mode.",
                 "You listen in one of Onira's five languages, on Android."],
    rival_if_en=["You are on iPhone or want to listen in a browser.",
                 "You want to pick from many voices, or a language other than Onira's five.",
                 "You want very long sessions or to edit the script yourself."],
    faq_en=[("Is Hypnothera free?",
             "Partly: a free account gets 25 credits, then a weekly top-up to 15 (about one "
             "minute of audio per credit), plus quick sessions of 30 seconds to 5 minutes, "
             "according to its site on December 1, 2026."),
            ("Do I need an account for Onira?",
             "No, neither for personalized sessions nor for ready-made ones.")])

VS["vs_inthemoment"][3].update(
    rival_en=["2 new sessions a day, 20 min max, kept 60 days", "Yes",
              "On their servers", "Session downloads with Pro", "iOS, Android, web",
              "18 languages with Pro", "Pro: £14.99/month (5 sessions a day, up to 45 min)"],
    card_en="Two sessions a day or no limit, online or on the phone: the comparison.",
    desc_en="Onira vs InTheMoment: free sessions, account, offline use, languages and prices "
            "compared from InTheMoment's own site, to choose the app that suits you.",
    lede_en="Both write a session from what you describe. InTheMoment mixes meditation and "
            "hypnosis and remembers your feedback; Onira is all about self-hypnosis, with no "
            "account and an AI that can run on the phone.",
    answer_en="Choose Onira if you want sessions with no account and no daily limit, written "
              "on the phone [if it can run the model](@PHONES@). Choose InTheMoment if you "
              "also want meditation, to edit the script, or languages beyond Onira's five, "
              "with an account.",
    onira_if_en=["Two sessions a day are not enough, or you don't want to count.",
                 "You don't want to create an account.",
                 "You want what you type to stay on the phone."],
    rival_if_en=["You want meditation and hypnosis in the same app.",
                 "You want to read and edit the script before listening (with Pro).",
                 "You are on iPhone or listen in a browser."],
    faq_en=[("Is InTheMoment free?",
             "Partly: the free plan lets you create two new sessions a day, of up to 20 "
             "minutes, kept for 60 days, according to its site on December 1, 2026."),
            ("Does Onira limit the number of sessions?",
             "No. Each personalized session comes with one ad, which a one-time purchase "
             "removes; there are no credits and no daily cap.")])

VS["vs_hypnova"][3].update(
    rival_en=["300+ ready-made sessions; 60 credits on sign-up for personalized sessions",
              "Yes, for credits", "On their servers", "Not stated", "iOS, Android, web",
              "Not stated", "Pro: $12.99/month (240 credits) or $99.99/year"],
    card_en="A large library with credits, or sessions written without counting: the comparison.",
    desc_en="Onira vs Hypnova: library, credits, account, offline use and prices compared "
            "from Hypnova's own site, to choose by the way you like to listen.",
    lede_en="Hypnova offers 300+ ready-made sessions and credits to have new ones written; "
            "Onira writes every session for you, with no credits and no account, using an AI "
            "that can run on the phone.",
    answer_en="Choose Hypnova if you like picking from a large library of ready-made sessions, "
              "on iPhone or Android. Choose Onira if you mostly want sessions written for your "
              "situation, with no credits and no account, written on the phone "
              "[if it can run the model](@PHONES@).",
    onira_if_en=["You mostly want personalized sessions, without watching a credit balance.",
                 "You don't want to create an account.",
                 "You want what you type to stay on the phone."],
    rival_if_en=["You want a large library of free ready-made sessions.",
                 "You are on iPhone or listen in a browser.",
                 "A few personalized sessions a month are enough for you."],
    faq_en=[("Is Hypnova free?",
             "Its 300+ ready-made sessions are free. Personalized sessions use credits, counted "
             "per minute of audio: 60 on sign-up, 240 a month with Pro, according to its site "
             "on December 1, 2026."),
            ("Does Onira have ready-made sessions?",
             "Yes, for every theme, playing without sending anything; but its idea is to write "
             "the session from what you tell it.")])

EN["guides"]["best_ai_apps"] = {
    "slug": "best-ai-hypnosis-apps",
    "nav": "AI hypnosis apps compared",
    "card": "Onira, Hypnothera, InTheMoment and Hypnova: free tier, account, offline, languages.",
    "title": "Best AI Hypnosis Apps in 2026, Compared | Onira",
    "desc": "Onira, Hypnothera, InTheMoment and Hypnova compared: free tier, account, offline "
            "use, Android, languages and prices, checked on their own sites.",
    "h1": "AI hypnosis apps compared (2026)",
    "lede": "Four apps write a hypnosis session from what you tell them. They are not alike for "
            "all that: what is free, the account, where the session is written and the "
            "languages change everything. This page is published by Onira; the facts about the "
            "other apps come from their own sites.",
    "answer": "If you want no account, no credits and nothing leaving your phone, Onira is the "
              "only one of the four that writes the session on the device, "
              "[if your phone can run it](/guides/which-phones-can-run-onira-offline/). If you "
              "are on iPhone, or want many voices and languages, Hypnothera and InTheMoment offer "
              "more, with an account and a limited free tier. Hypnova stands out for its free "
              "library of 300+ ready-made sessions.",
    "table": {
        "headers": [""] + ROWS_EN,
        "rows": [
            ["Onira"] + ONIRA_EN,
            ["Hypnothera"] + VS["vs_hypnothera"][3]["rival_en"],
            ["InTheMoment"] + VS["vs_inthemoment"][3]["rival_en"],
            ["Hypnova"] + VS["vs_hypnova"][3]["rival_en"],
        ],
        "caption": "Checked on December 1, 2026 on the Hypnothera, InTheMoment and Hypnova "
                   "websites. Store prices vary by country.",
    },
    "sections": [
        ("How we compared",
         ["We kept the apps that write a session from your own words, not those that only offer "
          "recordings. For each one we noted what its site states: what is free and for how "
          "long, whether you need an account, where the text is written, what works offline, "
          "platforms, languages and prices. We make Onira: read this table knowing that, and "
          "check prices when you subscribe, they change often."],
         []),
        ("If privacy matters most",
         ["Hypnothera, InTheMoment and Hypnova write the session on their servers, which means "
          "sending what you describe and, usually, creating an account. Onira writes the session "
          "on the phone when it has about 6 GB of RAM: what you type never leaves it, and it "
          "works in airplane mode. On a lighter phone, Onira Cloud takes over, only if you agree, "
          "with no account and without keeping the text."],
         []),
        ("If you want plenty of free sessions",
         ["Free means different things. Hypnothera counts in credits, about one minute of audio "
          "per credit, topped up each week. InTheMoment allows two new sessions a day. Hypnova "
          "offers a large ready-made library and credits to personalize. Onira counts nothing: "
          "each personalized session costs one ad."],
         []),
        ("If you are on iPhone or want many voices to choose from",
         ["Onira is Android only and has one voice per language, made for hypnosis. Hypnothera "
          "lists 100+ voices and 14 languages, InTheMoment 18 languages with Pro and the option "
          "to edit the script; both are also on iPhone and the web."],
         []),
        ("Compare two at a time",
         ["Each comparison in detail: [Onira vs Hypnothera](/guides/onira-vs-hypnothera/), "
          "[Onira vs InTheMoment](/guides/onira-vs-inthemoment/), "
          "[Onira vs Hypnova](/guides/onira-vs-hypnova/)."],
         []),
    ],
    "faq": [
        ("Which AI hypnosis app is really free?",
         "They all have a free part, limited in different ways: credits at Hypnothera and "
         "Hypnova, two sessions a day at InTheMoment. Onira has no credits and no limit: one "
         "ad per personalized session, which a one-time purchase removes."),
        ("Can an AI hypnosis app work without internet?",
         "Onira can write and narrate the session offline, on a phone with about 6 GB of RAM. "
         "The others write the session online; some then let you download the audio with a "
         "subscription."),
        ("Do these apps need an account?",
         "Hypnothera, InTheMoment and Hypnova do, at least to use credits or the daily free "
         "sessions. Onira has no account."),
        ("Does AI hypnosis replace a therapist?",
         "No. These apps are relaxation and self-hypnosis tools. For an anxiety disorder, "
         "depression, persistent pain or an addiction, talk to a doctor."),
    ],
}
_transpose(EN["guides"]["best_ai_apps"]["table"])

for _key, (_rival, _slug_fr, _slug_es, _facts) in VS.items():
    _vs("en", _key, _rival, "onira-vs-" + _rival.lower(), _facts)
    _vs("fr", _key, _rival, _slug_fr, _facts)
    _vs("es", _key, _rival, _slug_es, _facts)


# ------------------------------------------------------------- Power nap ----
# The app's "sleep_power_nap" template (PowerNapTemplates.kt): a short induction, ~20 minutes of
# silence, a wake-up; ~29 minutes in all, ready-made, the same in every language.

EN["themes"]["power_nap"] = {
    "slug": "power-nap",
    "nav": "Power nap",
    "card": "Fall asleep fast for twenty minutes, wake up clear-headed.",
    "title": "Power Nap Hypnosis: a 20-Minute Guided Nap | Onira",
    "desc": "A guided power nap: fall asleep fast, rest about twenty minutes in silence, then a gentle "
            "voice wakes you up. Free on Android, works offline.",
    "h1": "Power nap hypnosis: fall asleep fast, wake up clear",
    "lede": "A session for the middle of the day: twenty minutes when you could close your eyes, and a "
            "mind that will not switch off by itself.",
    "why_title": "Why a short nap needs a way in and a way out",
    "why": [
        "The hard part of a nap is rarely the sleep itself. It is getting there in the few minutes you "
        "have, then coming back without the heavy, foggy feeling of having slept too long.",
        "The session takes care of both ends. A short induction takes you down quickly, then the voice "
        "falls silent for about twenty minutes so you can sleep. When it comes back, it wakes you gently, "
        "before deep sleep has set in, which is what usually leaves people groggy.",
    ],
    "works_on": [
        "Dropping off quickly even when the day is still running in your head.",
        "Sleeping without watching the clock: the session keeps the time for you.",
        "Waking up to a voice rather than an alarm.",
        "Going back to the afternoon rested rather than heavy.",
    ],
    "expect": "The session lasts about half an hour: a few minutes to fall asleep, about twenty minutes "
              "of silence, a few minutes to wake up. It is a ready-made session in the Sleep theme, so it "
              "starts at once. Lie down somewhere quiet and set the volume loud enough to wake you.",
    "faq": [
        ("What if I don't fall asleep?",
         "That is fine. Twenty minutes of rest with your eyes closed still helps, and the voice at the end "
         "brings you back the same way."),
        ("Why twenty minutes and not longer?",
         "A short nap usually ends before deep sleep. Sleeping much longer often means waking from deep "
         "sleep, which can leave you groggy for a while."),
        ("Can I use it at night?",
         "For the night, use [a sleep session](/hypnosis/sleep/) instead: it lets you drift off and never "
         "wakes you up at the end."),
        ("Can I drive right after?",
         "Give yourself a few minutes once awake before driving or anything that needs full attention. If "
         "you are often very sleepy during the day, talk to a doctor."),
    ],
}

FR["themes"]["power_nap"] = {
    "slug": "micro-sieste",
    "nav": "Micro-sieste",
    "card": "S'endormir vite pour vingt minutes, se réveiller les idées claires.",
    "title": "Hypnose micro-sieste : sieste guidée de 20 minutes | Onira",
    "desc": "Une micro-sieste guidée : endormez-vous vite, reposez-vous une vingtaine de minutes en "
            "silence, puis une voix douce vous réveille. Gratuit, hors ligne.",
    "h1": "Hypnose pour la micro-sieste : s'endormir vite, se réveiller en forme",
    "lede": "Une séance pour le milieu de la journée : vingt minutes où vous pourriez fermer les yeux, "
            "et un esprit qui ne s'arrête pas tout seul.",
    "why_title": "Pourquoi une sieste courte a besoin d'une entrée et d'une sortie",
    "why": [
        "Le plus difficile dans une sieste, c'est rarement le sommeil lui-même. C'est d'y arriver dans "
        "les quelques minutes dont vous disposez, puis d'en revenir sans cette sensation lourde et "
        "brumeuse d'avoir dormi trop longtemps.",
        "La séance s'occupe des deux bouts. Une induction courte vous fait descendre vite, puis la voix "
        "se tait une vingtaine de minutes pour vous laisser dormir. Quand elle revient, elle vous réveille "
        "en douceur, avant le sommeil profond, celui qui laisse d'habitude groggy.",
    ],
    "works_on": [
        "S'endormir vite, même quand la journée tourne encore dans la tête.",
        "Dormir sans surveiller l'heure : la séance compte le temps pour vous.",
        "Se réveiller avec une voix plutôt qu'avec une alarme.",
        "Reprendre l'après-midi reposé plutôt qu'alourdi.",
    ],
    "expect": "La séance dure environ une demi-heure : quelques minutes pour s'endormir, une vingtaine "
              "de minutes de silence, quelques minutes de réveil. C'est une séance prête à l'emploi du "
              "thème Sommeil, elle démarre tout de suite. Allongez-vous au calme et réglez le volume assez "
              "fort pour qu'il vous réveille.",
    "faq": [
        ("Et si je ne m'endors pas ?",
         "Ce n'est pas grave. Vingt minutes de repos les yeux fermés font déjà du bien, et la voix de la "
         "fin vous ramène de la même façon."),
        ("Pourquoi vingt minutes et pas plus ?",
         "Une sieste courte se termine en général avant le sommeil profond. Dormir beaucoup plus longtemps "
         "fait souvent se réveiller en plein sommeil profond, ce qui peut laisser groggy un moment."),
        ("Puis-je l'utiliser le soir ?",
         "Pour la nuit, préférez [une séance de sommeil](/fr/hypnose/sommeil/) : elle vous laisse vous "
         "endormir et ne vous réveille pas à la fin."),
        ("Puis-je conduire juste après ?",
         "Laissez-vous quelques minutes une fois réveillé avant de conduire ou de faire quoi que ce soit "
         "qui demande toute votre attention. Si vous êtes souvent très somnolent dans la journée, parlez-en "
         "à un médecin."),
    ],
}

ES["themes"]["power_nap"] = {
    "slug": "microsiesta",
    "nav": "Microsiesta",
    "card": "Dormirte rápido veinte minutos y despertar con la mente despejada.",
    "title": "Hipnosis para la siesta: microsiesta de 20 min | Onira",
    "desc": "Una microsiesta guiada: te duermes rápido, descansas unos veinte minutos en silencio y una "
            "voz suave te despierta. Gratis en Android, sin conexión.",
    "h1": "Hipnosis para la microsiesta: dormirte rápido, despertar despejado",
    "lede": "Una sesión para mitad del día: veinte minutos en los que podrías cerrar los ojos, y una "
            "mente que no se apaga sola.",
    "why_title": "Por qué una siesta corta necesita una entrada y una salida",
    "why": [
        "Lo difícil de una siesta casi nunca es el sueño en sí. Es llegar a él en los pocos minutos que "
        "tienes, y luego volver sin esa sensación pesada y nublada de haber dormido demasiado.",
        "La sesión se ocupa de los dos extremos. Una inducción corta te lleva abajo rápido, luego la voz "
        "se calla unos veinte minutos para que duermas. Cuando vuelve, te despierta con suavidad, antes "
        "del sueño profundo, que es lo que suele dejar aturdido.",
    ],
    "works_on": [
        "Dormirte rápido aunque el día siga dando vueltas en la cabeza.",
        "Dormir sin mirar el reloj: la sesión lleva la cuenta por ti.",
        "Despertar con una voz en lugar de una alarma.",
        "Volver a la tarde descansado en lugar de pesado.",
    ],
    "expect": "La sesión dura una media hora: unos minutos para dormirte, unos veinte minutos de "
              "silencio y unos minutos para despertar. Es una sesión lista del tema Sueño, así que "
              "empieza al instante. Túmbate en un sitio tranquilo y pon el volumen lo bastante alto para "
              "que te despierte.",
    "faq": [
        ("¿Y si no me duermo?",
         "No pasa nada. Veinte minutos de descanso con los ojos cerrados ya ayudan, y la voz del final te "
         "trae de vuelta igual."),
        ("¿Por qué veinte minutos y no más?",
         "Una siesta corta suele terminar antes del sueño profundo. Dormir mucho más a menudo significa "
         "despertar en pleno sueño profundo, y eso puede dejarte aturdido un rato."),
        ("¿Puedo usarla por la noche?",
         "Para la noche, mejor [una sesión para dormir](/es/hipnosis/sueno/): te deja dormirte y no te "
         "despierta al final."),
        ("¿Puedo conducir justo después?",
         "Date unos minutos una vez despierto antes de conducir o de hacer algo que exija toda tu atención. "
         "Si a menudo tienes mucho sueño durante el día, consúltalo con un médico."),
    ],
}

PT["themes"]["power_nap"] = {
    "slug": "cochilo",
    "nav": "Cochilo",
    "card": "Pegue no sono rápido por vinte minutos e acorde com a mente clara.",
    "title": "Hipnose para cochilar: cochilo guiado de 20 minutos | Onira",
    "desc": "Um cochilo guiado: você pega no sono rápido, descansa uns vinte minutos em silêncio e uma "
            "voz suave te acorda. Grátis no Android, funciona offline.",
    "h1": "Hipnose para cochilar: pegar no sono rápido, acordar disposto",
    "lede": "Uma sessão para o meio do dia: vinte minutos em que você poderia fechar os olhos, e uma "
            "mente que não desliga sozinha.",
    "why_title": "Por que um cochilo curto precisa de uma entrada e de uma saída",
    "why": [
        "A parte difícil de um cochilo raramente é o sono em si. É chegar lá nos poucos minutos que você "
        "tem e depois voltar sem aquela sensação pesada e nebulosa de ter dormido demais.",
        "A sessão cuida das duas pontas. Uma indução curta leva você para baixo rapidamente, depois a voz "
        "se cala por uns vinte minutos para você dormir. Quando volta, ela te acorda com suavidade, antes "
        "do sono profundo, que é o que costuma deixar a pessoa grogue.",
    ],
    "works_on": [
        "Pegar no sono rápido, mesmo com o dia ainda girando na cabeça.",
        "Dormir sem olhar o relógio: a sessão conta o tempo por você.",
        "Acordar com uma voz em vez de um alarme.",
        "Voltar para a tarde descansado em vez de pesado.",
    ],
    "expect": "A sessão dura cerca de meia hora: alguns minutos para pegar no sono, uns vinte minutos de "
              "silêncio e alguns minutos para acordar. É uma sessão pronta do tema Sono, então começa na "
              "hora. Deite-se em um lugar tranquilo e deixe o volume alto o bastante para te acordar.",
    "faq": [
        ("E se eu não dormir?",
         "Tudo bem. Vinte minutos de descanso de olhos fechados já ajudam, e a voz do final traz você de "
         "volta do mesmo jeito."),
        ("Por que vinte minutos e não mais?",
         "Um cochilo curto costuma terminar antes do sono profundo. Dormir muito mais geralmente significa "
         "acordar no meio do sono profundo, o que pode deixar você grogue por um tempo."),
        ("Posso usar à noite?",
         "Para a noite, prefira [uma sessão para dormir](/pt/hipnose/dormir/): ela deixa você adormecer e "
         "não te acorda no final."),
        ("Posso dirigir logo depois?",
         "Espere alguns minutos depois de acordar antes de dirigir ou fazer algo que exija toda a sua "
         "atenção. Se você costuma sentir muito sono durante o dia, fale com um médico."),
    ],
}

DE["themes"]["power_nap"] = {
    "slug": "powernap",
    "nav": "Powernap",
    "card": "Schnell für zwanzig Minuten einschlafen und mit klarem Kopf aufwachen.",
    "title": "Powernap mit Hypnose: geführter 20-Minuten-Schlaf | Onira",
    "desc": "Ein geführter Powernap: schnell einschlafen, etwa zwanzig Minuten in Stille ruhen, dann "
            "weckt dich eine sanfte Stimme. Kostenlos, offline.",
    "h1": "Powernap mit Hypnose: schnell einschlafen, klar aufwachen",
    "lede": "Eine Sitzung für die Tagesmitte: zwanzig Minuten, in denen du die Augen schließen könntest, "
            "und ein Kopf, der nicht von selbst abschaltet.",
    "why_title": "Warum ein kurzer Schlaf einen Weg hinein und einen hinaus braucht",
    "why": [
        "Das Schwierige an einem Mittagsschlaf ist selten der Schlaf selbst. Es ist, in den paar Minuten, "
        "die du hast, dorthin zu kommen und danach ohne dieses schwere, benebelte Gefühl zurückzukehren, "
        "zu lange geschlafen zu haben.",
        "Die Sitzung kümmert sich um beide Enden. Eine kurze Einleitung bringt dich schnell nach unten, "
        "dann schweigt die Stimme etwa zwanzig Minuten, damit du schlafen kannst. Wenn sie zurückkommt, "
        "weckt sie dich sanft, bevor der Tiefschlaf einsetzt, der einen meist benommen zurücklässt.",
    ],
    "works_on": [
        "Schnell einschlafen, auch wenn der Tag noch im Kopf weiterläuft.",
        "Schlafen, ohne auf die Uhr zu schauen: die Sitzung behält die Zeit für dich im Blick.",
        "Von einer Stimme statt von einem Wecker geweckt werden.",
        "Erholt statt schwer in den Nachmittag zurückkehren.",
    ],
    "expect": "Die Sitzung dauert etwa eine halbe Stunde: ein paar Minuten zum Einschlafen, etwa zwanzig "
              "Minuten Stille, ein paar Minuten zum Aufwachen. Es ist eine fertige Sitzung im Thema "
              "Schlaf, sie startet also sofort. Leg dich an einen ruhigen Ort und stell die Lautstärke so "
              "ein, dass sie dich weckt.",
    "faq": [
        ("Was, wenn ich nicht einschlafe?",
         "Das macht nichts. Zwanzig Minuten Ruhe mit geschlossenen Augen tun schon gut, und die Stimme am "
         "Ende holt dich genauso zurück."),
        ("Warum zwanzig Minuten und nicht länger?",
         "Ein kurzer Schlaf endet meist vor dem Tiefschlaf. Wer deutlich länger schläft, wacht oft aus dem "
         "Tiefschlaf auf und kann danach eine Weile benommen sein."),
        ("Kann ich sie abends nutzen?",
         "Für die Nacht nimm lieber [eine Sitzung zum Einschlafen](/de/hypnose/schlafen/): Sie lässt dich "
         "einschlafen und weckt dich am Ende nicht."),
        ("Kann ich direkt danach Auto fahren?",
         "Gib dir nach dem Aufwachen ein paar Minuten, bevor du fährst oder etwas tust, das volle "
         "Aufmerksamkeit braucht. Wenn du tagsüber oft sehr müde bist, sprich mit einem Arzt."),
    ],
}


# ------------------------------------- Stage fright, exams, overthinking ----
# Added 2026-11-30. Fear of flying and procrastination were left out on purpose: `fear` already
# targets flying (title, desc, FAQ) and `motivation` already targets procrastination, so a second
# page would compete with the first for the same queries. Stage fright and exams lean on the app's
# "Stage fright" journey, which takes an exam or a talk and a date.

EN["themes"]["stage_fright"] = {
    "slug": "stage-fright",
    "nav": "Stage fright",
    "card": "Walk up to the microphone having already done it calmly.",
    "title": "Self-Hypnosis for Stage Fright and Public Speaking | Onira",
    "desc": "Guided self-hypnosis for stage fright: the talk, the speech or the performance, rehearsed "
            "calmly in a session written around your date. Free, can run offline.",
    "h1": "Self-hypnosis for stage fright and public speaking",
    "lede": "A session for the days before you speak or perform: the dry mouth, the shaking hands, the "
            "fear that your mind will go blank, rehearsed until the moment feels familiar.",
    "why_title": "Why rehearsing in a calm state helps with stage fright",
    "why": [
        "Stage fright is the body getting ready for a threat that is really an audience. The heart "
        "speeds up, the voice tightens, attention turns to the shaking and the blushing, and that is "
        "exactly what makes the words harder to find. Knowing the material well rarely switches the "
        "reaction off.",
        "A session works on the reaction rather than on the speech. Once you are settled, it walks you "
        "through the moment in detail: the minutes before, the first sentence, the faces in the room, a "
        "pause that is not a disaster. Rehearsed calmly a few times, the real moment stops being the "
        "first time.",
    ],
    "works_on": [
        "The physical signs of nerves: a racing heart, shaky hands, a tight voice.",
        "The fear of going blank, rehearsed as a pause you come back from.",
        "The feeling of being judged, so the audience becomes people again rather than a verdict.",
        "Your own date, if you type it in: a wedding speech, a pitch, a recital, an oral exam.",
    ],
    "expect": "Sessions run roughly 15 to 30 minutes and end by bringing you back to full alertness, so "
              "they fit the evening before as well as the morning itself. If the date is weeks away, the "
              "Stage fright journey in the app spreads a series of sessions over the time left.",
    "faq": [
        ("Will it stop me being nervous altogether?",
         "No, and that is not the goal. Some nerves come with anything that matters to you. A session "
         "aims at nerves you can still speak through, rather than nerves that take over."),
        ("When should I listen before a talk?",
         "The evening before and the morning of. Right before you go on, a full session is too long: "
         "use the anchor it leaves you with, a word or a gesture, instead."),
        ("How is this different from the confidence page?",
         "[Confidence](/hypnosis/confidence/) is broader: speaking up, meeting people, everyday "
         "situations. This page is about one moment in front of others, and the session is written "
         "around that date."),
        ("Does what I type leave my phone?",
         "Not [if your phone can run the model](/guides/which-phones-can-run-onira-offline/): the "
         "session is then written on the phone itself. Otherwise Onira Cloud writes it, only with your "
         "consent, and does not keep the text."),
    ],
}

FR["themes"]["stage_fright"] = {
    "slug": "trac-prise-de-parole",
    "nav": "Trac",
    "card": "Arriver au micro en l'ayant déjà vécu, au calme.",
    "title": "Auto-hypnose pour le trac et la prise de parole | Onira",
    "desc": "Auto-hypnose guidée contre le trac : l'exposé, le discours ou la scène, répétés au calme "
            "dans une séance écrite pour votre date. Gratuit, possible hors ligne.",
    "h1": "Auto-hypnose pour le trac et la peur de parler en public",
    "lede": "Une séance pour les jours qui précèdent une prise de parole ou une scène : la bouche sèche, "
            "les mains qui tremblent, la peur du trou noir, répétés jusqu'à ce que le moment devienne "
            "familier.",
    "why_title": "Pourquoi répéter au calme aide contre le trac",
    "why": [
        "Le trac, c'est le corps qui se prépare à une menace qui n'est en fait qu'un public. Le cœur "
        "accélère, la voix se serre, l'attention file vers les tremblements et le rouge aux joues, et "
        "c'est justement ce qui rend les mots difficiles à trouver. Bien connaître son texte suffit "
        "rarement à couper cette réaction.",
        "La séance travaille sur la réaction plutôt que sur le texte. Une fois que vous êtes posé, elle "
        "vous fait traverser le moment en détail : les minutes d'avant, la première phrase, les visages "
        "dans la salle, un silence qui n'a rien d'une catastrophe. Répété plusieurs fois au calme, le "
        "vrai moment cesse d'être une première fois.",
    ],
    "works_on": [
        "Les signes physiques du trac : le cœur qui s'emballe, les mains qui tremblent, la voix serrée.",
        "La peur du trou noir, répétée comme une pause dont on revient.",
        "Le regard des autres, pour que le public redevienne des personnes et non un verdict.",
        "Votre date, si vous l'écrivez : un discours de mariage, une soutenance, un oral, un concert.",
    ],
    "expect": "Les séances durent environ 15 à 30 minutes et se terminent par un retour à la pleine "
              "vigilance : elles conviennent la veille comme le matin même. Si la date est dans plusieurs "
              "semaines, le parcours Trac de l'appli répartit une série de séances sur le temps qui reste.",
    "faq": [
        ("Est-ce que je n'aurai plus du tout le trac ?",
         "Non, et ce n'est pas le but. Un peu de trac accompagne tout ce qui compte pour vous. La séance "
         "vise un trac avec lequel on peut encore parler, plutôt qu'un trac qui prend toute la place."),
        ("Quand l'écouter avant une prise de parole ?",
         "La veille au soir et le matin même. Juste avant de passer, une séance entière est trop longue : "
         "servez-vous plutôt de l'ancrage qu'elle vous laisse, un mot ou un geste."),
        ("Quelle différence avec la confiance en soi ?",
         "[La confiance en soi](/fr/hypnose/confiance-en-soi/) couvre plus large : oser parler, "
         "rencontrer des gens, le quotidien. Cette page porte sur un moment précis devant les autres, et "
         "la séance s'écrit autour de cette date."),
        ("Ce que j'écris quitte-t-il mon téléphone ?",
         "Non, [si votre téléphone peut faire tourner le modèle](/fr/guides/telephones-compatibles-hors-ligne/) : "
         "la séance est alors écrite sur le téléphone lui-même. Sinon, Onira Cloud l'écrit, seulement "
         "avec votre accord, sans conserver le texte."),
    ],
}

ES["themes"]["stage_fright"] = {
    "slug": "miedo-a-hablar-en-publico",
    "nav": "Hablar en público",
    "card": "Llegar al micrófono habiéndolo vivido ya con calma.",
    "title": "Autohipnosis para el miedo a hablar en público | Onira",
    "desc": "Autohipnosis guiada para el miedo escénico: la exposición, el discurso o el escenario, "
            "ensayados con calma en una sesión escrita para tu fecha. Gratis.",
    "h1": "Autohipnosis para el miedo escénico y hablar en público",
    "lede": "Una sesión para los días antes de hablar o actuar: la boca seca, las manos que tiemblan, el "
            "miedo a quedarte en blanco, ensayados hasta que el momento te resulte conocido.",
    "why_title": "Por qué ensayar con calma ayuda con el miedo escénico",
    "why": [
        "El miedo escénico es el cuerpo preparándose para una amenaza que en realidad es un público. El "
        "corazón se acelera, la voz se cierra, la atención se va al temblor y al sonrojo, y justo eso "
        "hace que las palabras cuesten más. Saberte bien el texto rara vez apaga esa reacción.",
        "La sesión trabaja la reacción, no el discurso. Cuando ya estás tranquilo, te lleva por el "
        "momento con detalle: los minutos de antes, la primera frase, las caras de la sala, una pausa "
        "que no es ningún desastre. Ensayado con calma varias veces, el momento real deja de ser la "
        "primera vez.",
    ],
    "works_on": [
        "Las señales físicas de los nervios: el corazón acelerado, las manos temblorosas, la voz tensa.",
        "El miedo a quedarte en blanco, ensayado como una pausa de la que se vuelve.",
        "La sensación de ser juzgado, para que el público vuelva a ser personas y no un veredicto.",
        "Tu propia fecha, si la escribes: un discurso de boda, una defensa de tesis, una entrevista, "
        "un concierto.",
    ],
    "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote a la plena alerta, así "
              "que sirven la noche antes y la misma mañana. Si la fecha está a varias semanas, el "
              "recorrido Nervios escénicos de la app reparte una serie de sesiones en el tiempo que queda.",
    "faq": [
        ("¿Dejaré de ponerme nervioso del todo?",
         "No, y no es el objetivo. Algo de nervios acompaña a todo lo que te importa. La sesión apunta a "
         "unos nervios con los que todavía puedes hablar, no a unos que lo ocupan todo."),
        ("¿Cuándo escucharla antes de hablar?",
         "La noche antes y la misma mañana. Justo antes de salir, una sesión entera es demasiado larga: "
         "usa el ancla que te deja, una palabra o un gesto."),
        ("¿En qué se diferencia de la confianza en uno mismo?",
         "[La confianza en uno mismo](/es/hipnosis/confianza-en-uno-mismo/) es más amplia: atreverte a "
         "hablar, conocer gente, el día a día. Esta página trata de un momento concreto delante de otros, "
         "y la sesión se escribe para esa fecha."),
        ("¿Lo que escribo sale de mi teléfono?",
         "No, [si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/): la sesión se "
         "escribe entonces en el propio teléfono. Si no, la escribe Onira Cloud, solo con tu permiso, y "
         "no guarda el texto."),
    ],
}

PT["themes"]["stage_fright"] = {
    "slug": "medo-de-falar-em-publico",
    "nav": "Falar em público",
    "card": "Chegar ao microfone já tendo vivido isso com calma.",
    "title": "Auto-hipnose para o medo de falar em público | Onira",
    "desc": "Auto-hipnose guiada para o medo de falar em público: a apresentação, o discurso ou o palco, "
            "ensaiados com calma em uma sessão escrita para a sua data. Grátis.",
    "h1": "Auto-hipnose para o medo de falar em público",
    "lede": "Uma sessão para os dias antes de falar ou se apresentar: a boca seca, as mãos tremendo, o "
            "medo de dar um branco, ensaiados até o momento ficar familiar.",
    "why_title": "Por que ensaiar com calma ajuda no medo de palco",
    "why": [
        "O medo de palco é o corpo se preparando para uma ameaça que, na verdade, é uma plateia. O "
        "coração dispara, a voz trava, a atenção vai para o tremor e para o rosto vermelho, e é "
        "exatamente isso que faz as palavras sumirem. Saber bem o conteúdo raramente desliga essa reação.",
        "A sessão trabalha a reação, não o discurso. Depois que você está tranquilo, ela percorre o "
        "momento em detalhe: os minutos antes, a primeira frase, os rostos na sala, uma pausa que não é "
        "nenhum desastre. Ensaiado com calma algumas vezes, o momento real deixa de ser a primeira vez.",
    ],
    "works_on": [
        "Os sinais físicos do nervosismo: coração acelerado, mãos tremendo, voz presa.",
        "O medo de dar um branco, ensaiado como uma pausa da qual você volta.",
        "A sensação de ser julgado, para que a plateia volte a ser gente, e não um veredito.",
        "A sua data, se você escrever: um discurso de casamento, a defesa do TCC, uma entrevista, "
        "um recital.",
    ],
    "expect": "As sessões duram cerca de 15 a 30 minutos e terminam trazendo você de volta ao estado de "
              "alerta total, então servem tanto na noite anterior quanto na manhã do dia. Se a data está a "
              "algumas semanas, a jornada Medo de palco do app distribui uma série de sessões pelo tempo "
              "que falta.",
    "faq": [
        ("Vou parar de ficar nervoso de vez?",
         "Não, e esse não é o objetivo. Um pouco de nervosismo acompanha tudo o que importa para você. A "
         "sessão mira um nervosismo com o qual você ainda consegue falar, e não um que toma conta de tudo."),
        ("Quando ouvir antes de uma apresentação?",
         "Na noite anterior e na manhã do dia. Logo antes de entrar, uma sessão inteira é longa demais: "
         "use a âncora que ela deixa, uma palavra ou um gesto."),
        ("Qual a diferença para a página de confiança?",
         "[A confiança](/pt/hipnose/autoconfianca/) é mais ampla: se posicionar, conhecer pessoas, o dia "
         "a dia. Esta página trata de um momento específico diante dos outros, e a sessão é escrita para "
         "essa data."),
        ("O que eu escrevo sai do meu celular?",
         "Não, [se o seu celular roda o modelo](/pt/guias/celulares-compativeis-offline/): a sessão é "
         "escrita no próprio aparelho. Se não, o Onira Cloud escreve a sessão, só com a sua autorização, "
         "e não guarda o texto."),
    ],
}

DE["themes"]["stage_fright"] = {
    "slug": "lampenfieber",
    "nav": "Lampenfieber",
    "card": "Ans Mikrofon treten, nachdem du es schon in Ruhe erlebt hast.",
    "title": "Selbsthypnose gegen Lampenfieber und Redeangst | Onira",
    "desc": "Geführte Selbsthypnose gegen Lampenfieber: Vortrag, Rede oder Auftritt, in Ruhe geprobt in "
            "einer Sitzung, die für deinen Termin geschrieben wird. Kostenlos.",
    "h1": "Selbsthypnose gegen Lampenfieber und Angst vor dem Reden",
    "lede": "Eine Sitzung für die Tage vor dem Vortrag oder dem Auftritt: der trockene Mund, die "
            "zitternden Hände, die Angst vor dem Blackout, so lange geprobt, bis der Moment vertraut wirkt.",
    "why_title": "Warum ruhiges Proben gegen Lampenfieber hilft",
    "why": [
        "Lampenfieber ist der Körper, der sich auf eine Bedrohung vorbereitet, die in Wahrheit ein "
        "Publikum ist. Das Herz rast, die Stimme wird eng, die Aufmerksamkeit wandert zum Zittern und zum "
        "Erröten, und genau das macht es schwer, die Worte zu finden. Den Text gut zu können, schaltet "
        "diese Reaktion selten ab.",
        "Die Sitzung arbeitet an der Reaktion, nicht an der Rede. Sobald du zur Ruhe gekommen bist, "
        "führt sie dich genau durch den Moment: die Minuten davor, den ersten Satz, die Gesichter im "
        "Raum, eine Pause, die keine Katastrophe ist. Ein paar Mal in Ruhe geprobt, ist der echte Moment "
        "nicht mehr das erste Mal.",
    ],
    "works_on": [
        "Die körperlichen Zeichen der Nervosität: Herzklopfen, zitternde Hände, eine enge Stimme.",
        "Die Angst vor dem Blackout, geprobt als Pause, aus der du wieder herausfindest.",
        "Das Gefühl, bewertet zu werden, damit das Publikum wieder aus Menschen besteht statt aus einem "
        "Urteil.",
        "Deinen Termin, wenn du ihn eingibst: eine Hochzeitsrede, eine Präsentation im Job, ein "
        "Vorspiel, eine mündliche Prüfung.",
    ],
    "expect": "Sitzungen dauern etwa 15 bis 30 Minuten und enden mit einer Rückkehr zur vollen Wachheit, "
              "sie passen also zum Vorabend wie zum Morgen selbst. Liegt der Termin noch Wochen entfernt, "
              "verteilt das Programm Lampenfieber in der App eine Reihe von Sitzungen über die "
              "verbleibende Zeit.",
    "faq": [
        ("Bin ich danach gar nicht mehr nervös?",
         "Nein, und das ist auch nicht das Ziel. Etwas Nervosität gehört zu allem, was dir wichtig ist. "
         "Die Sitzung zielt auf eine Nervosität, mit der du noch sprechen kannst, nicht auf eine, die "
         "alles übernimmt."),
        ("Wann höre ich sie vor einem Auftritt?",
         "Am Vorabend und am Morgen selbst. Direkt vor dem Auftritt ist eine ganze Sitzung zu lang: "
         "Nutze dann den Anker, den sie dir mitgibt, ein Wort oder eine Geste."),
        ("Was ist der Unterschied zum Selbstvertrauen?",
         "[Selbstvertrauen](/de/hypnose/selbstbewusstsein/) ist breiter: sich trauen, etwas zu sagen, "
         "Menschen kennenlernen, der Alltag. Hier geht es um einen bestimmten Moment vor anderen, und die "
         "Sitzung wird um diesen Termin herum geschrieben."),
        ("Verlässt das, was ich eingebe, mein Handy?",
         "Nein, [wenn dein Handy das Modell ausführen kann](/de/ratgeber/kompatible-handys-offline/): "
         "Dann wird die Sitzung auf dem Handy selbst geschrieben. Sonst schreibt sie Onira Cloud, nur mit "
         "deiner Zustimmung, und speichert den Text nicht."),
    ],
}

EN["themes"]["exams"] = {
    "slug": "exam-anxiety",
    "nav": "Exams",
    "card": "Walk into the exam room with a clear head.",
    "title": "Self-Hypnosis for Exam Anxiety and Test Nerves | Onira",
    "desc": "Guided self-hypnosis for exam stress: calmer revision evenings, sleep the night before, a "
            "clear head on the day. Written around your own exam. Free.",
    "h1": "Self-hypnosis for exam anxiety",
    "lede": "A session for exam season: the revision evenings that never feel like enough, the night "
            "before, and the morning your stomach knots on the way in.",
    "why_title": "Why exam nerves get in the way of what you know",
    "why": [
        "Most people who go blank in an exam knew the answer the day before. Stress narrows attention "
        "onto the clock, the person next to you and the fear of failing, and what you revised gets "
        "harder to reach. The blank is a problem of state far more often than a problem of knowledge.",
        "A session works on that state. It settles the body first, then rehearses the day step by step: "
        "arriving, sitting down, turning the paper over, starting with a question you can answer. "
        "Rehearsed calmly, the morning of the exam feels like something you have already been through.",
    ],
    "works_on": [
        "Revision evenings that run on worry rather than work.",
        "Sleep the night before, when the mind keeps checking what it might have forgotten.",
        "The moment of going blank, rehearsed as a pause you come back from.",
        "Your own exam, if you type it in: finals, a driving test, an oral, a professional certification.",
    ],
    "expect": "Sessions run roughly 15 to 30 minutes and end by bringing you back to full alertness, so "
              "they fit before a revision block or on the morning of the exam. If the exam is weeks away, "
              "the app's Stage fright journey can be set for an exam and spreads several sessions over "
              "the time left.",
    "faq": [
        ("Will it help me remember more?",
         "It adds nothing you have not studied. What it can do is lower the stress that makes revised "
         "material hard to reach. For the studying itself, the "
         "[memory and learning](/hypnosis/memory-and-learning/) page is more specific."),
        ("When is the best time to listen?",
         "Daily during the revision weeks, then on the morning of the exam. The night before, choose a "
         "[sleep session](/hypnosis/sleep/) instead, so it does not end by waking you up."),
        ("What if it is much more than nerves?",
         "If exam stress stops you sleeping for weeks, makes you skip exams or comes with panic attacks, "
         "talk to a doctor, your school's counselling service or a psychologist. Onira is a relaxation "
         "aid, not a treatment."),
    ],
}

FR["themes"]["exams"] = {
    "slug": "examens",
    "nav": "Examens",
    "card": "Entrer dans la salle d'examen la tête claire.",
    "title": "Auto-hypnose pour le stress des examens | Onira",
    "desc": "Auto-hypnose guidée contre le stress des examens : des révisions plus sereines, le sommeil la "
            "veille, la tête claire le jour J. Écrite autour de votre examen.",
    "h1": "Auto-hypnose pour le stress des examens",
    "lede": "Une séance pour la période des examens : les soirs de révision qui ne semblent jamais "
            "suffire, la veille, et le matin où le ventre se noue en chemin.",
    "why_title": "Pourquoi le stress bloque ce que vous savez",
    "why": [
        "La plupart de ceux qui ont un trou à l'examen connaissaient la réponse la veille. Le stress "
        "resserre l'attention sur l'horloge, le voisin et la peur d'échouer, et ce que vous avez révisé "
        "devient plus difficile à atteindre. Le trou noir vient bien plus souvent de l'état dans lequel "
        "on est que de ce qu'on sait.",
        "La séance travaille sur cet état. Elle calme d'abord le corps, puis répète la journée étape par "
        "étape : arriver, s'asseoir, retourner la copie, commencer par une question que vous savez "
        "traiter. Répété au calme, le matin de l'examen ressemble à quelque chose que vous avez déjà vécu.",
    ],
    "works_on": [
        "Les soirs de révision qui tournent à l'inquiétude plus qu'au travail.",
        "Le sommeil la veille, quand l'esprit vérifie sans cesse ce qu'il aurait oublié.",
        "Le trou noir, répété comme une pause dont on revient.",
        "Votre examen, si vous l'écrivez : le bac, le code, un partiel, un concours, un oral.",
    ],
    "expect": "Les séances durent environ 15 à 30 minutes et se terminent par un retour à la pleine "
              "vigilance : elles se placent avant une session de révision ou le matin de l'épreuve. Si "
              "l'examen est dans plusieurs semaines, le parcours Trac de l'appli peut être réglé sur un "
              "examen et répartit plusieurs séances jusqu'à la date.",
    "faq": [
        ("Est-ce que je retiendrai mieux ?",
         "La séance n'ajoute rien que vous n'ayez pas travaillé. Elle peut en revanche faire baisser le "
         "stress qui rend vos révisions difficiles à retrouver. Pour l'apprentissage lui-même, la page "
         "[mémoire et révisions](/fr/hypnose/memoire-et-apprentissage/) est plus précise."),
        ("Quand l'écouter ?",
         "Chaque jour pendant les révisions, puis le matin de l'examen. La veille au soir, choisissez "
         "plutôt [une séance de sommeil](/fr/hypnose/sommeil/), qui ne vous réveille pas à la fin."),
        ("Et si c'est bien plus que du trac ?",
         "Si le stress vous empêche de dormir depuis des semaines, vous fait manquer des épreuves ou "
         "s'accompagne de crises d'angoisse, parlez-en à un médecin, au service de santé de votre "
         "établissement ou à un psychologue. Onira est une aide à la détente, pas un traitement."),
    ],
}

ES["themes"]["exams"] = {
    "slug": "examenes",
    "nav": "Exámenes",
    "card": "Entrar al examen con la cabeza despejada.",
    "title": "Autohipnosis para los nervios de los exámenes | Onira",
    "desc": "Autohipnosis guiada para la ansiedad ante los exámenes: estudiar con más calma, dormir la "
            "noche antes y tener la cabeza clara el día del examen. Gratis.",
    "h1": "Autohipnosis para la ansiedad ante los exámenes",
    "lede": "Una sesión para la época de exámenes: las tardes de estudio que nunca parecen suficientes, "
            "la noche antes y la mañana en que se te hace un nudo en el estómago de camino.",
    "why_title": "Por qué los nervios bloquean lo que sabes",
    "why": [
        "Casi todos los que se quedan en blanco en un examen sabían la respuesta el día anterior. El "
        "estrés estrecha la atención sobre el reloj, el de al lado y el miedo a suspender, y lo que "
        "estudiaste se vuelve más difícil de alcanzar. El bloqueo viene mucho más a menudo del estado en "
        "que estás que de lo que sabes.",
        "La sesión trabaja ese estado. Primero calma el cuerpo y luego ensaya el día paso a paso: "
        "llegar, sentarte, dar la vuelta al examen, empezar por una pregunta que sabes responder. "
        "Ensayada con calma, la mañana del examen se parece a algo que ya has vivido.",
    ],
    "works_on": [
        "Las tardes de estudio que se van en preocupación más que en trabajo.",
        "El sueño de la noche antes, cuando la mente repasa una y otra vez lo que podría haber olvidado.",
        "El quedarse en blanco, ensayado como una pausa de la que se vuelve.",
        "Tu propio examen, si lo escribes: selectividad, oposiciones, el teórico del carnet, un final.",
    ],
    "expect": "Las sesiones duran entre 15 y 30 minutos y terminan devolviéndote a la plena alerta: van "
              "bien antes de un bloque de estudio o la mañana del examen. Si el examen está a varias "
              "semanas, el recorrido Nervios escénicos de la app puede ajustarse a un examen y reparte "
              "varias sesiones hasta la fecha.",
    "faq": [
        ("¿Me ayudará a recordar más?",
         "No añade nada que no hayas estudiado. Lo que sí puede hacer es bajar el estrés que hace difícil "
         "recuperar lo que estudiaste. Para el estudio en sí, la página de "
         "[memoria y aprendizaje](/es/hipnosis/memoria-y-aprendizaje/) es más concreta."),
        ("¿Cuándo escucharla?",
         "Cada día durante el estudio y luego la mañana del examen. La noche antes, mejor "
         "[una sesión para dormir](/es/hipnosis/sueno/), que no te despierta al final."),
        ("¿Y si va mucho más allá de los nervios?",
         "Si la ansiedad te impide dormir durante semanas, te hace faltar a exámenes o viene con ataques "
         "de pánico, habla con un médico, con el servicio de orientación de tu centro o con un psicólogo. "
         "Onira es una ayuda para relajarte, no un tratamiento."),
    ],
}

PT["themes"]["exams"] = {
    "slug": "provas-e-concursos",
    "nav": "Provas",
    "card": "Entrar na prova com a cabeça no lugar.",
    "title": "Auto-hipnose para ansiedade em provas e concursos | Onira",
    "desc": "Auto-hipnose guiada para a ansiedade de prova: estudar com mais calma, dormir na véspera e "
            "ter a cabeça clara no dia. Escrita para a sua prova. Grátis.",
    "h1": "Auto-hipnose para ansiedade em provas",
    "lede": "Uma sessão para a época de provas: as noites de estudo que nunca parecem suficientes, a "
            "véspera e a manhã em que o estômago dá um nó no caminho.",
    "why_title": "Por que o nervosismo bloqueia o que você sabe",
    "why": [
        "Quase todo mundo que dá um branco na prova sabia a resposta no dia anterior. O estresse estreita "
        "a atenção no relógio, no colega do lado e no medo de reprovar, e o que você estudou fica mais "
        "difícil de acessar. O branco vem muito mais do estado em que você está do que do que você sabe.",
        "A sessão trabalha esse estado. Primeiro acalma o corpo, depois ensaia o dia passo a passo: "
        "chegar, sentar, virar a prova, começar por uma questão que você sabe responder. Ensaiada com "
        "calma, a manhã da prova parece algo que você já viveu.",
    ],
    "works_on": [
        "As noites de estudo que viram preocupação em vez de trabalho.",
        "O sono da véspera, quando a cabeça fica conferindo o que pode ter esquecido.",
        "O branco, ensaiado como uma pausa da qual você volta.",
        "A sua prova, se você escrever: o ENEM, um vestibular, um concurso, a prova da autoescola.",
    ],
    "expect": "As sessões duram cerca de 15 a 30 minutos e terminam trazendo você de volta ao estado de "
              "alerta total: funcionam antes de um bloco de estudo ou na manhã da prova. Se a prova está a "
              "algumas semanas, a jornada Medo de palco do app pode ser configurada para uma prova e "
              "distribui várias sessões até a data.",
    "faq": [
        ("Vou lembrar mais do conteúdo?",
         "A sessão não acrescenta nada que você não estudou. O que ela pode fazer é baixar o estresse que "
         "dificulta acessar o que você estudou. Para o estudo em si, a página de "
         "[memória e aprendizado](/pt/hipnose/memoria-e-aprendizado/) é mais específica."),
        ("Quando é melhor ouvir?",
         "Todos os dias durante os estudos e depois na manhã da prova. Na véspera à noite, prefira "
         "[uma sessão para dormir](/pt/hipnose/dormir/), que não te acorda no final."),
        ("E se for muito mais do que nervosismo?",
         "Se a ansiedade te impede de dormir há semanas, faz você faltar a provas ou vem com crises de "
         "pânico, converse com um médico, com o apoio psicológico da sua escola ou faculdade ou com um "
         "psicólogo. O Onira é uma ajuda para relaxar, não um tratamento."),
    ],
}

DE["themes"]["exams"] = {
    "slug": "pruefungsangst",
    "nav": "Prüfungsangst",
    "card": "Mit klarem Kopf in den Prüfungsraum gehen.",
    "title": "Selbsthypnose gegen Prüfungsangst | Onira",
    "desc": "Geführte Selbsthypnose gegen Prüfungsangst: ruhiger lernen, in der Nacht davor schlafen, "
            "am Prüfungstag klar denken. Für deine Prüfung geschrieben.",
    "h1": "Selbsthypnose gegen Prüfungsangst",
    "lede": "Eine Sitzung für die Prüfungszeit: die Lernabende, die sich nie nach genug anfühlen, die "
            "Nacht davor und der Morgen, an dem sich auf dem Weg der Magen zusammenzieht.",
    "why_title": "Warum Nervosität blockiert, was du weißt",
    "why": [
        "Die meisten, die in einer Prüfung einen Blackout haben, kannten die Antwort am Tag davor. "
        "Stress verengt die Aufmerksamkeit auf die Uhr, den Nachbarn und die Angst durchzufallen, und das "
        "Gelernte wird schwerer erreichbar. Der Blackout liegt viel öfter am Zustand als am Wissen.",
        "Die Sitzung arbeitet an diesem Zustand. Sie beruhigt zuerst den Körper und probt dann den Tag "
        "Schritt für Schritt: ankommen, hinsetzen, das Blatt umdrehen, mit einer Frage anfangen, die du "
        "beantworten kannst. In Ruhe geprobt, fühlt sich der Prüfungsmorgen an wie etwas, das du schon "
        "erlebt hast.",
    ],
    "works_on": [
        "Lernabende, die mehr aus Sorgen als aus Lernen bestehen.",
        "Den Schlaf in der Nacht davor, wenn der Kopf ständig prüft, was er vergessen haben könnte.",
        "Den Blackout, geprobt als Pause, aus der du zurückkommst.",
        "Deine eigene Prüfung, wenn du sie eingibst: Abitur, Führerscheinprüfung, eine Klausur, das "
        "Staatsexamen.",
    ],
    "expect": "Sitzungen dauern etwa 15 bis 30 Minuten und enden mit einer Rückkehr zur vollen Wachheit: "
              "Sie passen vor eine Lerneinheit oder an den Morgen der Prüfung. Ist die Prüfung noch Wochen "
              "entfernt, lässt sich das Programm Lampenfieber in der App auf eine Prüfung einstellen und "
              "verteilt mehrere Sitzungen bis zum Termin.",
    "faq": [
        ("Kann ich mir danach mehr merken?",
         "Die Sitzung fügt nichts hinzu, was du nicht gelernt hast. Sie kann aber den Stress senken, der "
         "das Gelernte schwer abrufbar macht. Fürs Lernen selbst ist die Seite "
         "[Gedächtnis und Lernen](/de/hypnose/lernen-und-gedaechtnis/) genauer."),
        ("Wann höre ich sie am besten?",
         "Täglich in der Lernphase und dann am Morgen der Prüfung. Am Vorabend nimm lieber "
         "[eine Sitzung zum Einschlafen](/de/hypnose/schlafen/), die dich am Ende nicht weckt."),
        ("Und wenn es weit mehr ist als Nervosität?",
         "Wenn dir die Angst seit Wochen den Schlaf raubt, dich Prüfungen verpassen lässt oder mit "
         "Panikattacken kommt, sprich mit deiner Ärztin oder deinem Arzt, der psychologischen Beratung "
         "deiner Schule oder Uni oder einer Psychotherapeutin. Onira ist eine Entspannungshilfe, keine "
         "Behandlung."),
    ],
}

EN["themes"]["rumination"] = {
    "slug": "overthinking",
    "nav": "Overthinking",
    "card": "Step off the loop of the same thoughts going round.",
    "title": "Self-Hypnosis for Overthinking and Racing Thoughts | Onira",
    "desc": "Guided self-hypnosis for overthinking: when the same thoughts loop for hours, a session gives "
            "your attention somewhere else to rest. Free, can run offline.",
    "h1": "Self-hypnosis for overthinking and racing thoughts",
    "lede": "A session for when your mind replays the same conversation, the same mistake or the same "
            "worry, and thinking about it harder only feeds the loop.",
    "why_title": "Why you cannot think your way out of a thought loop",
    "why": [
        "Rumination feels like problem solving, which is why it is so hard to stop. Each pass promises "
        "that this time the answer will come, and each pass mostly adds tension. Telling yourself to stop "
        "thinking about it tends to bring the thought straight back.",
        "A session does not argue with the thought. It moves your attention somewhere slower and more "
        "physical: the weight of the body, the voice, an image that unfolds at its own pace. The thought "
        "can still come, but it no longer fills the whole room. With practice, that shift gets easier to "
        "make on your own.",
    ],
    "works_on": [
        "The replay: a conversation, a mistake, a decision you keep reopening.",
        "The tension that builds in the jaw, the chest and the shoulders while the mind races.",
        "A simple way back to the present, to use when a loop starts.",
        "Evenings, if you want the loop gone before bed: a sleep session lets you drift off at the end.",
    ],
    "expect": "Sessions run roughly 15 to 30 minutes. A daytime session ends by bringing you back to full "
              "alertness; at night, a sleep session ends quietly instead. What people describe is a "
              "stretch of quiet that gets easier to reach with regular use, not a mind that never loops "
              "again.",
    "faq": [
        ("Is overthinking the same as anxiety?",
         "They often go together, but overthinking is the loop itself: going over the past or rehearsing "
         "the future without getting anywhere. If fear is in the foreground, the "
         "[anxiety](/hypnosis/anxiety/) page fits better."),
        ("What if the thoughts wake me at night?",
         "Then a session written for the night is the right tool: see "
         "[waking up at night](/hypnosis/waking-up-at-night/)."),
        ("When should I talk to someone?",
         "If the thoughts take up most of your day, keep you from sleeping for weeks, or turn dark or "
         "hopeless, see a doctor or a psychologist. Rumination that heavy deserves more than an app, and "
         "professional help works."),
        ("Does what I type leave my phone?",
         "Not [if your phone can run the model](/guides/which-phones-can-run-onira-offline/): the "
         "session is then written on the phone itself. Otherwise Onira Cloud writes it, only with your "
         "consent, and does not keep the text."),
    ],
}

FR["themes"]["rumination"] = {
    "slug": "ruminations",
    "nav": "Ruminations",
    "card": "Sortir de la boucle des pensées qui tournent en rond.",
    "title": "Auto-hypnose pour arrêter de ruminer | Onira",
    "desc": "Auto-hypnose guidée contre les ruminations : quand les mêmes pensées tournent en boucle, une "
            "séance donne à votre attention un autre endroit où se poser.",
    "h1": "Auto-hypnose pour arrêter de ruminer",
    "lede": "Une séance pour quand l'esprit rejoue la même conversation, la même erreur ou la même "
            "inquiétude, et qu'y penser plus fort ne fait que relancer la boucle.",
    "why_title": "Pourquoi on ne sort pas d'une rumination en réfléchissant",
    "why": [
        "Ruminer ressemble à chercher une solution, c'est pour cela qu'il est si difficile d'arrêter. "
        "Chaque tour promet que cette fois la réponse viendra, et chaque tour ajoute surtout de la "
        "tension. Se dire d'arrêter d'y penser ramène en général la pensée aussitôt.",
        "La séance ne discute pas avec la pensée. Elle déplace votre attention vers quelque chose de plus "
        "lent et de plus physique : le poids du corps, la voix, une image qui se déroule à son rythme. La "
        "pensée peut revenir, mais elle n'occupe plus toute la place. Avec un peu de pratique, ce "
        "déplacement devient plus facile à faire seul.",
    ],
    "works_on": [
        "Le film qui repasse : une conversation, une erreur, une décision que vous rouvrez sans cesse.",
        "La tension qui monte dans la mâchoire, la poitrine et les épaules pendant que l'esprit s'emballe.",
        "Un chemin simple pour revenir au présent, à utiliser quand une boucle démarre.",
        "Le soir, si vous voulez couper la boucle avant de dormir : une séance de sommeil vous laisse "
        "vous endormir à la fin.",
    ],
    "expect": "Les séances durent environ 15 à 30 minutes. En journée, la séance se termine par un retour "
              "à la pleine vigilance ; le soir, une séance de sommeil se termine en douceur. On décrit "
              "surtout un moment de calme plus facile à retrouver avec la pratique, pas un esprit qui ne "
              "tournerait plus jamais en rond.",
    "faq": [
        ("Ruminer, est-ce de l'anxiété ?",
         "Les deux vont souvent ensemble, mais la rumination, c'est la boucle elle-même : repasser le "
         "passé ou répéter l'avenir sans avancer. Si c'est la peur qui domine, la page "
         "[anxiété](/fr/hypnose/anxiete/) convient mieux."),
        ("Et si les pensées me réveillent la nuit ?",
         "Alors une séance écrite pour la nuit est le bon outil : voyez "
         "[les réveils nocturnes](/fr/hypnose/reveil-nocturne/)."),
        ("Quand en parler à quelqu'un ?",
         "Si les pensées occupent l'essentiel de vos journées, vous empêchent de dormir depuis des "
         "semaines ou deviennent sombres, voyez un médecin ou un psychologue. Une rumination aussi lourde "
         "mérite mieux qu'une appli, et l'aide d'un professionnel fonctionne."),
        ("Ce que j'écris quitte-t-il mon téléphone ?",
         "Non, [si votre téléphone peut faire tourner le modèle](/fr/guides/telephones-compatibles-hors-ligne/) : "
         "la séance est alors écrite sur le téléphone lui-même. Sinon, Onira Cloud l'écrit, seulement "
         "avec votre accord, sans conserver le texte."),
    ],
}

ES["themes"]["rumination"] = {
    "slug": "pensar-demasiado",
    "nav": "Pensar demasiado",
    "card": "Salir del bucle de los mismos pensamientos dando vueltas.",
    "title": "Autohipnosis para dejar de pensar demasiado | Onira",
    "desc": "Autohipnosis guiada para los pensamientos repetitivos: cuando la mente da vueltas a lo mismo "
            "sin parar, una sesión le da a tu atención otro sitio donde posarse.",
    "h1": "Autohipnosis para dejar de darle vueltas a todo",
    "lede": "Una sesión para cuando la mente repite la misma conversación, el mismo error o la misma "
            "preocupación, y pensarlo más solo alimenta el bucle.",
    "why_title": "Por qué no se sale de un bucle pensando",
    "why": [
        "Rumiar se parece a resolver un problema, y por eso cuesta tanto parar. Cada vuelta promete que "
        "esta vez llegará la respuesta, y cada vuelta sobre todo añade tensión. Decirte que dejes de "
        "pensarlo suele traer el pensamiento de vuelta enseguida.",
        "La sesión no discute con el pensamiento. Lleva tu atención a algo más lento y más físico: el "
        "peso del cuerpo, la voz, una imagen que se despliega a su ritmo. El pensamiento puede volver, "
        "pero ya no ocupa todo el espacio. Con práctica, ese cambio se vuelve más fácil de hacer por tu "
        "cuenta.",
    ],
    "works_on": [
        "La escena que se repite: una conversación, un error, una decisión que vuelves a abrir una y otra vez.",
        "La tensión que sube a la mandíbula, el pecho y los hombros mientras la mente se acelera.",
        "Un camino sencillo de vuelta al presente, para usar cuando empieza un bucle.",
        "La noche, si quieres cortar el bucle antes de dormir: una sesión para dormir te deja dormirte "
        "al final.",
    ],
    "expect": "Las sesiones duran entre 15 y 30 minutos. De día, la sesión termina devolviéndote a la "
              "plena alerta; de noche, una sesión para dormir termina con suavidad. Lo que se suele "
              "describir es un rato de calma más fácil de encontrar con la práctica, no una mente que "
              "nunca vuelva a dar vueltas.",
    "faq": [
        ("¿Pensar demasiado es ansiedad?",
         "Suelen ir juntos, pero pensar demasiado es el bucle en sí: repasar el pasado o ensayar el futuro "
         "sin avanzar. Si lo que manda es el miedo, la página de [ansiedad](/es/hipnosis/ansiedad/) "
         "encaja mejor."),
        ("¿Y si los pensamientos me despiertan de noche?",
         "Entonces lo adecuado es una sesión escrita para la noche: mira "
         "[despertares nocturnos](/es/hipnosis/despertares-nocturnos/)."),
        ("¿Cuándo hablarlo con alguien?",
         "Si los pensamientos ocupan casi todo tu día, no te dejan dormir durante semanas o se vuelven "
         "oscuros, consulta a un médico o a un psicólogo. Unos pensamientos tan pesados merecen más que "
         "una app, y la ayuda profesional funciona."),
        ("¿Lo que escribo sale de mi teléfono?",
         "No, [si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/): la sesión se "
         "escribe entonces en el propio teléfono. Si no, la escribe Onira Cloud, solo con tu permiso, y "
         "no guarda el texto."),
    ],
}

PT["themes"]["rumination"] = {
    "slug": "pensar-demais",
    "nav": "Pensar demais",
    "card": "Sair do looping dos mesmos pensamentos girando.",
    "title": "Auto-hipnose para parar de pensar demais | Onira",
    "desc": "Auto-hipnose guiada para pensamentos repetitivos: quando a cabeça fica girando em torno "
            "da mesma coisa, a sessão dá à sua atenção outro lugar para pousar.",
    "h1": "Auto-hipnose para parar de pensar demais",
    "lede": "Uma sessão para quando a cabeça repete a mesma conversa, o mesmo erro ou a mesma "
            "preocupação, e pensar mais só alimenta o looping.",
    "why_title": "Por que não dá para sair de um looping pensando",
    "why": [
        "Remoer parece resolver um problema, e é por isso que é tão difícil parar. Cada volta promete que "
        "agora a resposta vem, e cada volta acrescenta mais tensão do que qualquer outra coisa. Mandar a "
        "si mesmo parar de pensar nisso costuma trazer o pensamento de volta na hora.",
        "A sessão não discute com o pensamento. Ela leva a sua atenção para algo mais lento e mais "
        "físico: o peso do corpo, a voz, uma imagem que se desenrola no próprio ritmo. O pensamento pode "
        "voltar, mas já não ocupa todo o espaço. Com a prática, essa mudança fica mais fácil de fazer por "
        "conta própria.",
    ],
    "works_on": [
        "A cena que se repete: uma conversa, um erro, uma decisão que você reabre o tempo todo.",
        "A tensão que sobe na mandíbula, no peito e nos ombros enquanto a cabeça acelera.",
        "Um caminho simples de volta ao presente, para usar quando um looping começa.",
        "A noite, se você quer cortar o looping antes de dormir: uma sessão para dormir deixa você "
        "adormecer no final.",
    ],
    "expect": "As sessões duram cerca de 15 a 30 minutos. De dia, a sessão termina trazendo você de volta "
              "ao estado de alerta; à noite, uma sessão para dormir termina com suavidade. O que as "
              "pessoas descrevem é um momento de calma mais fácil de alcançar com a prática, e não uma "
              "cabeça que nunca mais gira em falso.",
    "faq": [
        ("Pensar demais é ansiedade?",
         "Os dois costumam andar juntos, mas pensar demais é o looping em si: remoer o passado ou ensaiar "
         "o futuro sem sair do lugar. Se o que predomina é o medo, a página de "
         "[ansiedade](/pt/hipnose/ansiedade/) é mais adequada."),
        ("E se os pensamentos me acordam de madrugada?",
         "Aí o certo é uma sessão escrita para a noite: veja "
         "[acordar de madrugada](/pt/hipnose/acordar-de-madrugada/)."),
        ("Quando conversar com alguém?",
         "Se os pensamentos ocupam quase todo o seu dia, tiram o seu sono há semanas ou ficam sombrios, "
         "procure um médico ou um psicólogo. Pensamentos tão pesados merecem mais do que um app, e a "
         "ajuda profissional funciona."),
        ("O que eu escrevo sai do meu celular?",
         "Não, [se o seu celular roda o modelo](/pt/guias/celulares-compativeis-offline/): a sessão é "
         "escrita no próprio aparelho. Se não, o Onira Cloud escreve a sessão, só com a sua autorização, "
         "e não guarda o texto."),
    ],
}

DE["themes"]["rumination"] = {
    "slug": "gedankenkarussell",
    "nav": "Gedankenkarussell",
    "card": "Aus der Schleife der immer gleichen Gedanken aussteigen.",
    "title": "Selbsthypnose gegen das Gedankenkarussell | Onira",
    "desc": "Geführte Selbsthypnose gegen Grübeln: Wenn dieselben Gedanken stundenlang kreisen, gibt eine "
            "Sitzung deiner Aufmerksamkeit einen anderen Ort zum Ausruhen.",
    "h1": "Selbsthypnose gegen Grübeln und das Gedankenkarussell",
    "lede": "Eine Sitzung für die Momente, in denen dein Kopf dasselbe Gespräch, denselben Fehler oder "
            "dieselbe Sorge abspielt und mehr Nachdenken die Schleife nur weiter antreibt.",
    "why_title": "Warum man sich aus einer Gedankenschleife nicht herausdenken kann",
    "why": [
        "Grübeln fühlt sich an wie Problemlösen, deshalb ist es so schwer aufzuhören. Jede Runde "
        "verspricht, dass die Antwort diesmal kommt, und jede Runde bringt vor allem mehr Anspannung. Dir "
        "selbst zu sagen, du sollst nicht mehr daran denken, holt den Gedanken meist sofort zurück.",
        "Die Sitzung diskutiert nicht mit dem Gedanken. Sie lenkt deine Aufmerksamkeit auf etwas "
        "Langsameres und Körperlicheres: das Gewicht des Körpers, die Stimme, ein Bild, das sich in "
        "seinem eigenen Tempo entfaltet. Der Gedanke darf wiederkommen, aber er füllt nicht mehr den "
        "ganzen Raum. Mit etwas Übung gelingt dir dieser Wechsel auch allein immer leichter.",
    ],
    "works_on": [
        "Die Szene, die sich wiederholt: ein Gespräch, ein Fehler, eine Entscheidung, die du immer wieder "
        "aufmachst.",
        "Die Anspannung in Kiefer, Brust und Schultern, während der Kopf rast.",
        "Einen einfachen Weg zurück in die Gegenwart, wenn eine Schleife anfängt.",
        "Den Abend, wenn du das Karussell vor dem Schlafen anhalten willst: Eine Sitzung zum Einschlafen "
        "lässt dich am Ende einschlafen.",
    ],
    "expect": "Sitzungen dauern etwa 15 bis 30 Minuten. Tagsüber endet die Sitzung mit einer Rückkehr zur "
              "vollen Wachheit, abends endet eine Sitzung zum Einschlafen sanft. Die meisten beschreiben "
              "eine ruhige Phase, die mit regelmäßiger Übung leichter erreichbar wird, keinen Kopf, der "
              "nie wieder kreist.",
    "faq": [
        ("Ist Grübeln dasselbe wie Angst?",
         "Beides kommt oft zusammen, aber Grübeln ist die Schleife selbst: Vergangenes durchkauen oder die "
         "Zukunft durchspielen, ohne voranzukommen. Steht die Angst im Vordergrund, passt die Seite "
         "[Angst](/de/hypnose/angst/) besser."),
        ("Und wenn mich die Gedanken nachts wecken?",
         "Dann ist eine Sitzung für die Nacht das richtige Werkzeug: siehe "
         "[nächtliches Aufwachen](/de/hypnose/naechtliches-aufwachen/)."),
        ("Wann sollte ich mit jemandem sprechen?",
         "Wenn die Gedanken den größten Teil deines Tages einnehmen, dir seit Wochen den Schlaf rauben "
         "oder düster werden, wende dich an eine Ärztin, einen Arzt oder eine Psychotherapeutin. So "
         "schweres Grübeln verdient mehr als eine App, und professionelle Hilfe wirkt."),
        ("Verlässt das, was ich eingebe, mein Handy?",
         "Nein, [wenn dein Handy das Modell ausführen kann](/de/ratgeber/kompatible-handys-offline/): "
         "Dann wird die Sitzung auf dem Handy selbst geschrieben. Sonst schreibt sie Onira Cloud, nur mit "
         "deiner Zustimmung, und speichert den Text nicht."),
    ],
}


# ------------------------------------------------------------------ Sport ----
# Added 2026-12-01. Leans on the app's "Sport performance" journey (JourneyProgram.SPORT): the
# listener picks competition or training, what holds them back (the pressure, keeping focus,
# coming back from an injury) and their sport; an optional competition date pulls the phases
# forward, and on the day itself a 4-minute "Get ready for the moment" session is offered.
# Descriptive only: no promise of results, and the injury line defers to the physio or doctor.

EN["themes"]["sport"] = {
    "slug": "sports",
    "nav": "Sport",
    "card": "Arrive at the start line focused, with the pressure where it belongs.",
    "title": "Sports Hypnosis: Self-Hypnosis for Athletes | Onira",
    "desc": "Guided self-hypnosis for sport: mental preparation, focus and composure under pressure, "
            "in sessions written for your sport and your competition. Free.",
    "h1": "Sports hypnosis: self-hypnosis for mental preparation",
    "lede": "Sessions for the mental side of your sport: the pressure before a race or a match, the focus "
            "that slips, the doubt after an injury, worked on calmly over the weeks before your "
            "competition.",
    "why_title": "Why mental rehearsal in a calm state helps athletes",
    "why": [
        "Most athletes know the gap between training and competition. The body can do the movement, "
        "but on the day the pressure tightens the muscles, attention drifts to the result or the "
        "opponent, and one mistake sets off a chain of doubts. Training harder rarely closes that gap "
        "on its own.",
        "Mental rehearsal is the part a session can help with. Once you are settled, it takes you "
        "through your sport in detail: the warm-up, the start, the movement flowing, a mistake you "
        "recover from and leave behind. Practised calmly over several sessions, that state becomes "
        "easier to find again when it counts.",
    ],
    "works_on": [
        "The pressure of the moment: the nerves before a race, a match or a fight.",
        "Keeping your focus on the next action rather than on the score or the crowd.",
        "Recovering your composure after a mistake, instead of letting it cost the next point.",
        "Trust in your body when you come back from an injury, once you are cleared to train.",
        "Your own sport and date, if you type them in: a marathon, a tennis final, a judo grading.",
    ],
    "expect": "In the app, the Sport performance journey asks what you are working on, competition or "
              "training, what holds you back and which sport you practise. It moves through four phases: "
              "easing the pressure, building your best state and a personal anchor, mental rehearsal, "
              "then carrying it into every training session. A competition date brings the phases "
              "forward. Each session is about 35, 12 or 4 minutes, your choice, and on the day itself a "
              "4-minute session takes you back to that focused state.",
    "faq": [
        ("Will it make me faster or win more?",
         "Onira promises no result, and no app can. Your training builds the performance. A session works "
         "on the state around it: the pressure, the focus, the doubts, so that more of what you trained "
         "is there on the day."),
        ("When should I listen before a competition?",
         "On the evenings of the weeks before, and a short session on training days. On competition "
         "day, the 4-minute session or the anchor it left you with, a word or a gesture, is enough: "
         "never listen while you warm up, drive or train."),
        ("Can it help me come back from an injury?",
         "It works on confidence, not on the injury: the fear of getting hurt again, the hesitation in "
         "a movement. Your physio or doctor decides when and how you go back to training; follow them "
         "first."),
        ("How is this different from the focus and confidence pages?",
         "[Focus](/hypnosis/focus/) and [confidence](/hypnosis/confidence/) are ready-made sessions for "
         "everyday life. This page is about your sport: the journey is written around the sport you "
         "practise, what holds you back and your competition date."),
        ("Does what I type leave my phone?",
         "Not [if your phone can run the model](/guides/which-phones-can-run-onira-offline/): the "
         "session is then written on the phone itself. Otherwise Onira Cloud writes it, only with your "
         "consent, and does not keep the text."),
    ],
}

FR["themes"]["sport"] = {
    "slug": "sport",
    "nav": "Sport",
    "card": "Arriver au départ concentré, la pression à sa juste place.",
    "title": "Hypnose et sport : préparation mentale guidée | Onira",
    "desc": "Auto-hypnose guidée pour le sport : préparation mentale, concentration et sang-froid, "
            "dans des séances écrites pour votre sport et votre compétition. Gratuit.",
    "h1": "Hypnose et sport : l'auto-hypnose pour la préparation mentale",
    "lede": "Des séances pour le côté mental de votre sport : la pression avant une course ou un match, "
            "la concentration qui s'échappe, le doute après une blessure, travaillés au calme dans les "
            "semaines qui précèdent votre compétition.",
    "why_title": "Pourquoi la répétition mentale au calme aide les sportifs",
    "why": [
        "La plupart des sportifs connaissent l'écart entre l'entraînement et la compétition. Le corps "
        "sait faire le geste, mais le jour J la pression crispe les muscles, l'attention part vers le "
        "résultat ou l'adversaire, et une erreur déclenche une cascade de doutes. S'entraîner plus dur "
        "suffit rarement à combler cet écart.",
        "La répétition mentale, c'est la part sur laquelle une séance peut aider. Une fois que vous êtes "
        "posé, elle vous fait traverser votre sport en détail : l'échauffement, le départ, le geste qui "
        "coule, une erreur dont on se remet et qu'on laisse derrière soi. Travaillé au calme sur "
        "plusieurs séances, cet état devient plus facile à retrouver quand ça compte.",
    ],
    "works_on": [
        "La pression du moment : la boule au ventre avant une course, un match ou un combat.",
        "Garder sa concentration sur la prochaine action plutôt que sur le score ou le public.",
        "Retrouver son sang-froid après une erreur, au lieu de la payer sur le point suivant.",
        "La confiance dans son corps au retour de blessure, une fois la reprise autorisée.",
        "Votre sport et votre date, si vous les écrivez : un marathon, une finale de tennis, un "
        "passage de grade en judo.",
    ],
    "expect": "Dans l'appli, le parcours Performance sportive vous demande sur quoi vous travaillez, "
              "compétition ou entraînement, ce qui vous freine et quel sport vous pratiquez. Il avance "
              "en quatre phases : relâcher la pression, construire votre meilleur état et un ancrage "
              "personnel, la répétition mentale, puis l'emporter à chaque entraînement. Une date de "
              "compétition avance les phases. Chaque séance dure environ 35, 12 ou 4 minutes, au "
              "choix, et le jour même une séance de 4 minutes vous ramène à cet état de concentration.",
    "faq": [
        ("Est-ce que ça va me faire gagner ?",
         "Onira ne promet aucun résultat, et aucune appli ne le peut. C'est l'entraînement qui construit "
         "la performance. La séance travaille sur l'état autour : la pression, la concentration, les "
         "doutes, pour que le jour J vous ayez accès à davantage de ce que vous avez travaillé."),
        ("Quand écouter les séances avant une compétition ?",
         "Le soir, dans les semaines qui précèdent, et une séance courte les jours d'entraînement. Le "
         "jour de la compétition, la séance de 4 minutes ou l'ancrage qu'elle vous laisse, un mot ou un "
         "geste, suffit : jamais pendant l'échauffement, au volant ou à l'entraînement."),
        ("Est-ce utile pour un retour de blessure ?",
         "Elle travaille sur la confiance, pas sur la blessure : la peur de se refaire mal, l'hésitation "
         "dans un geste. C'est votre kiné ou votre médecin qui décide quand et comment reprendre ; "
         "suivez d'abord leur avis."),
        ("Quelle différence avec la concentration et la confiance en soi ?",
         "[La concentration](/fr/hypnose/concentration/) et [la confiance en soi](/fr/hypnose/confiance-en-soi/) "
         "sont des séances prêtes à l'emploi pour le quotidien. Cette page porte sur votre sport : le "
         "parcours s'écrit autour du sport que vous pratiquez, de ce qui vous freine et de votre date "
         "de compétition."),
        ("Ce que j'écris quitte-t-il mon téléphone ?",
         "Non, [si votre téléphone peut faire tourner le modèle](/fr/guides/telephones-compatibles-hors-ligne/) : "
         "la séance est alors écrite sur le téléphone lui-même. Sinon, Onira Cloud l'écrit, seulement "
         "avec votre accord, sans conserver le texte."),
    ],
}

ES["themes"]["sport"] = {
    "slug": "deportiva",
    "nav": "Deporte",
    "card": "Llegar a la salida concentrado, con la presión en su sitio.",
    "title": "Hipnosis deportiva: autohipnosis para deportistas | Onira",
    "desc": "Autohipnosis guiada para el deporte: preparación mental, concentración y calma bajo presión, "
            "en sesiones escritas para tu deporte y tu competición. Gratis.",
    "h1": "Hipnosis deportiva: autohipnosis para la preparación mental",
    "lede": "Sesiones para la parte mental de tu deporte: la presión antes de una carrera o un partido, "
            "la concentración que se escapa, la duda después de una lesión, trabajadas con calma en las "
            "semanas antes de tu competición.",
    "why_title": "Por qué el ensayo mental con calma ayuda a los deportistas",
    "why": [
        "Casi todos los deportistas conocen la distancia entre el entrenamiento y la competición. El "
        "cuerpo sabe hacer el gesto, pero el día de la prueba la presión tensa los músculos, la "
        "atención se va al resultado o al rival, y un error desata una cadena de dudas. Entrenar más "
        "fuerte rara vez cierra esa distancia por sí solo.",
        "El ensayo mental es la parte en la que una sesión puede ayudar. Cuando ya estás tranquilo, te "
        "lleva por tu deporte con detalle: el calentamiento, la salida, el gesto que fluye, un error del "
        "que te recuperas y que dejas atrás. Practicado con calma en varias sesiones, ese estado se "
        "vuelve más fácil de recuperar cuando cuenta.",
    ],
    "works_on": [
        "La presión del momento: los nervios antes de una carrera, un partido o un combate.",
        "Mantener la concentración en la siguiente acción y no en el marcador o el público.",
        "Recuperar la calma tras un error, en lugar de pagarlo en el punto siguiente.",
        "La confianza en tu cuerpo al volver de una lesión, una vez que te han dado el alta deportiva.",
        "Tu deporte y tu fecha, si los escribes: un maratón, una final de pádel, un examen de cinturón.",
    ],
    "expect": "En la app, el recorrido Rendimiento deportivo te pregunta en qué estás trabajando, "
              "competición o entrenamiento, qué te frena y qué deporte practicas. Avanza en cuatro fases: "
              "soltar la presión, construir tu mejor estado y un ancla personal, el ensayo mental, y "
              "después llevarlo a cada entrenamiento. Una fecha de competición adelanta las fases. Cada "
              "sesión dura unos 35, 12 o 4 minutos, a tu elección, y el mismo día una sesión de 4 "
              "minutos te devuelve a ese estado de concentración.",
    "faq": [
        ("¿Me hará ganar o rendir más?",
         "Onira no promete ningún resultado, y ninguna app puede hacerlo. El rendimiento lo construye tu "
         "entrenamiento. La sesión trabaja el estado que lo rodea: la presión, la concentración, las "
         "dudas, para que el día de la prueba tengas más acceso a lo que has entrenado."),
        ("¿Cuándo escucharla antes de una competición?",
         "Por la noche, en las semanas previas, y una sesión corta los días de entrenamiento. El día de la "
         "competición basta con la sesión de 4 minutos o el ancla que te deja, una palabra o un gesto: "
         "nunca mientras calientas, conduces o entrenas."),
        ("¿Sirve para volver de una lesión?",
         "Trabaja la confianza, no la lesión: el miedo a volver a hacerte daño, la duda en un gesto. Tu "
         "fisioterapeuta o tu médico deciden cuándo y cómo vuelves a entrenar; sigue primero su criterio."),
        ("¿En qué se diferencia de la concentración y la confianza?",
         "[La concentración](/es/hipnosis/concentracion/) y [la confianza en uno mismo](/es/hipnosis/confianza-en-uno-mismo/) "
         "son sesiones listas para el día a día. Esta página trata de tu deporte: el recorrido se escribe "
         "en torno al deporte que practicas, lo que te frena y tu fecha de competición."),
        ("¿Lo que escribo sale de mi teléfono?",
         "No, [si tu teléfono lo permite](/es/guias/telefonos-compatibles-sin-conexion/): la sesión se "
         "escribe entonces en el propio teléfono. Si no, la escribe Onira Cloud, solo con tu permiso, y "
         "no guarda el texto."),
    ],
}

PT["themes"]["sport"] = {
    "slug": "esportiva",
    "nav": "Esporte",
    "card": "Chegar à largada focado, com a pressão no lugar certo.",
    "title": "Hipnose esportiva: auto-hipnose para atletas | Onira",
    "desc": "Auto-hipnose guiada para o esporte: preparação mental, foco e calma sob pressão, em sessões "
            "escritas para o seu esporte e a data da sua competição. Grátis.",
    "h1": "Hipnose esportiva: auto-hipnose para a preparação mental",
    "lede": "Sessões para o lado mental do seu esporte: a pressão antes de uma prova ou de um jogo, o foco "
            "que escapa, a dúvida depois de uma lesão, trabalhados com calma nas semanas antes da sua "
            "competição.",
    "why_title": "Por que o ensaio mental com calma ajuda atletas",
    "why": [
        "Quase todo atleta conhece a distância entre o treino e a competição. O corpo sabe fazer o "
        "movimento, mas no dia a pressão trava os músculos, a atenção vai para o resultado ou para o "
        "adversário, e um erro dispara uma sequência de dúvidas. Treinar mais pesado raramente fecha "
        "essa distância sozinho.",
        "O ensaio mental é a parte em que uma sessão pode ajudar. Depois que você está tranquilo, ela "
        "percorre o seu esporte em detalhe: o aquecimento, a largada, o movimento fluindo, um erro do "
        "qual você se recupera e deixa para trás. Praticado com calma em várias sessões, esse estado "
        "fica mais fácil de reencontrar quando importa.",
    ],
    "works_on": [
        "A pressão do momento: o nervosismo antes de uma prova, um jogo ou uma luta.",
        "Manter o foco na próxima ação, e não no placar ou na torcida.",
        "Recuperar a calma depois de um erro, em vez de pagar por ele no ponto seguinte.",
        "A confiança no corpo ao voltar de uma lesão, depois de liberado para treinar.",
        "O seu esporte e a sua data, se você escrever: uma maratona, uma final de vôlei, um exame de "
        "faixa no jiu-jítsu.",
    ],
    "expect": "No app, a jornada Desempenho no esporte pergunta no que você está trabalhando, competição "
              "ou treino, o que segura você e qual esporte você pratica. Ela avança em quatro fases: "
              "soltar a pressão, construir o seu melhor estado e uma âncora pessoal, o ensaio mental, e "
              "depois levar isso para cada treino. Uma data de competição adianta as fases. Cada sessão "
              "dura cerca de 35, 12 ou 4 minutos, à sua escolha, e no próprio dia uma sessão de 4 minutos "
              "traz você de volta a esse estado de foco.",
    "faq": [
        ("Vai me fazer ganhar ou render mais?",
         "O Onira não promete nenhum resultado, e nenhum app pode prometer. Quem constrói o desempenho é "
         "o seu treino. A sessão trabalha o estado em volta: a pressão, o foco, as dúvidas, para que no "
         "dia você tenha mais acesso ao que treinou."),
        ("Quando ouvir antes de uma competição?",
         "À noite, nas semanas anteriores, e uma sessão curta nos dias de treino. No dia da competição, "
         "basta a sessão de 4 minutos ou a âncora que ela deixa, uma palavra ou um gesto: nunca durante o "
         "aquecimento, dirigindo ou treinando."),
        ("Ajuda a voltar de uma lesão?",
         "Ela trabalha a confiança, não a lesão: o medo de se machucar de novo, a hesitação em um "
         "movimento. Quem decide quando e como você volta a treinar é o seu fisioterapeuta ou médico; "
         "siga primeiro a orientação deles."),
        ("Qual a diferença para as páginas de foco e de confiança?",
         "[Foco](/pt/hipnose/foco-e-concentracao/) e [autoconfiança](/pt/hipnose/autoconfianca/) são "
         "sessões prontas para o dia a dia. Esta página trata do seu esporte: a jornada é escrita em "
         "torno do esporte que você pratica, do que segura você e da data da sua competição."),
        ("O que eu escrevo sai do meu celular?",
         "Não, [se o seu celular roda o modelo](/pt/guias/celulares-compativeis-offline/): a sessão é "
         "escrita no próprio aparelho. Se não, o Onira Cloud escreve a sessão, só com a sua autorização, "
         "e não guarda o texto."),
    ],
}

DE["themes"]["sport"] = {
    "slug": "sport",
    "nav": "Sport",
    "card": "Konzentriert an den Start gehen, der Druck dort, wo er hingehört.",
    "title": "Hypnose im Sport: mentale Stärke mit Selbsthypnose | Onira",
    "desc": "Geführte Selbsthypnose im Sport: mentale Vorbereitung, Fokus und Ruhe unter Druck, in "
            "Sitzungen für deinen Sport und deinen Wettkampf. Kostenlos.",
    "h1": "Hypnose im Sport: Selbsthypnose für mentale Stärke",
    "lede": "Sitzungen für die mentale Seite deines Sports: der Druck vor einem Rennen oder einem Spiel, "
            "der Fokus, der abreißt, der Zweifel nach einer Verletzung, in Ruhe bearbeitet in den Wochen "
            "vor deinem Wettkampf.",
    "why_title": "Warum mentales Training in Ruhe Sportlern hilft",
    "why": [
        "Fast alle Sportler kennen die Lücke zwischen Training und Wettkampf. Der Körper kann die "
        "Bewegung, aber am Tag selbst verspannt der Druck die Muskeln, die Aufmerksamkeit wandert zum "
        "Ergebnis oder zum Gegner, und ein Fehler löst eine Kette von Zweifeln aus. Härter zu "
        "trainieren schließt diese Lücke selten allein.",
        "Mentales Training ist der Teil, bei dem eine Sitzung helfen kann. Sobald du zur Ruhe gekommen "
        "bist, führt sie dich genau durch deinen Sport: das Aufwärmen, den Start, die Bewegung, die "
        "fließt, einen Fehler, von dem du dich erholst und den du hinter dir lässt. In mehreren Sitzungen "
        "in Ruhe geübt, wird dieser Zustand leichter wiederzufinden, wenn es darauf ankommt.",
    ],
    "works_on": [
        "Der Druck des Moments: die Nervosität vor einem Rennen, einem Spiel oder einem Kampf.",
        "Den Fokus auf der nächsten Aktion halten statt auf dem Spielstand oder dem Publikum.",
        "Nach einem Fehler die Ruhe wiederfinden, statt ihn mit dem nächsten Punkt zu bezahlen.",
        "Vertrauen in den eigenen Körper beim Comeback nach einer Verletzung, sobald du wieder "
        "trainieren darfst.",
        "Dein Sport und dein Termin, wenn du sie eingibst: ein Marathon, ein Tennisfinale, eine "
        "Gürtelprüfung im Judo.",
    ],
    "expect": "In der App fragt dich das Programm Sportliche Leistung, woran du arbeitest, Wettkampf oder "
              "Training, was dich bremst und welchen Sport du machst. Es läuft in vier Phasen: den Druck "
              "lösen, deinen besten Zustand und einen persönlichen Anker aufbauen, mentales Training, "
              "dann alles in jedes Training mitnehmen. Ein Wettkampftermin zieht die Phasen nach vorn. "
              "Jede Sitzung dauert etwa 35, 12 oder 4 Minuten, nach deiner Wahl, und am Tag selbst bringt "
              "dich eine 4-Minuten-Sitzung zurück in diesen fokussierten Zustand.",
    "faq": [
        ("Werde ich dadurch schneller oder gewinne öfter?",
         "Onira verspricht kein Ergebnis, und keine App kann das. Die Leistung baut dein Training auf. "
         "Die Sitzung arbeitet am Zustand drumherum: am Druck, am Fokus, an den Zweifeln, damit am Tag "
         "selbst mehr von dem abrufbar ist, was du trainiert hast."),
        ("Wann höre ich die Sitzungen vor einem Wettkampf?",
         "Abends in den Wochen davor und eine kurze Sitzung an Trainingstagen. Am Wettkampftag reicht "
         "die 4-Minuten-Sitzung oder der Anker, den sie dir mitgibt, ein Wort oder eine Geste: nie "
         "beim Aufwärmen, beim Autofahren oder beim Training."),
        ("Hilft es beim Comeback nach einer Verletzung?",
         "Sie arbeitet am Vertrauen, nicht an der Verletzung: an der Angst, sich wieder wehzutun, am "
         "Zögern in einer Bewegung. Wann und wie du wieder trainierst, entscheiden deine "
         "Physiotherapeutin oder dein Arzt; richte dich zuerst nach ihnen."),
        ("Was ist der Unterschied zu Konzentration und Selbstvertrauen?",
         "[Konzentration](/de/hypnose/konzentration/) und [Selbstvertrauen](/de/hypnose/selbstbewusstsein/) "
         "sind fertige Sitzungen für den Alltag. Hier geht es um deinen Sport: Das Programm wird um den "
         "Sport, den du machst, um das, was dich bremst, und um deinen Wettkampftermin herum geschrieben."),
        ("Verlässt das, was ich eingebe, mein Handy?",
         "Nein, [wenn dein Handy das Modell ausführen kann](/de/ratgeber/kompatible-handys-offline/): "
         "Dann wird die Sitzung auf dem Handy selbst geschrieben. Sonst schreibt sie Onira Cloud, nur mit "
         "deiner Zustimmung, und speichert den Text nicht."),
    ],
}


# ----------------------------------------------------------------- dreams ----
#
# Remembering dreams and lucid dreaming (#68 in the app repo): one hub, three beginner
# pages and seven advanced ones, specified in the app repo's docs/dreams/SITE_GUIDES.md.
# Every claim and figure comes from docs/dreams/RESEARCH.md and is cited in the copy by
# its number there, {S7}; the risk wording follows docs/dreams/SAFETY.md. Wording rules:
# lucid dreams are only "train / practise / increase your chances", never promised, and
# hypnosis is never said to make them more likely than the same technique without it.
#
# The guide fields used here beyond the usual ones (see build.build_guide): `level`,
# `parent`, `children`, `sources`, `safety_box`, `cta`. The advanced pages are planned but
# not written yet: their keys are in GUIDES and in the `children` lists, and the "Go
# further" cards appear by themselves once a page is published in that language.

# The research dossier's sources. `checked` is False where RESEARCH.md marks the entry
# ⚠️ (cited second-hand or a detail unconfirmed): audit.py warns about every published
# page citing one, because the dossier says to fix it before the page goes live.
SOURCES = {
    "S1": {"authors": "Schredl, M.", "year": 2002,
           "title": "Questionnaires and diaries as research instruments in dream research: Methodological issues",
           "journal": "Dreaming, 12(1), 17–26", "doi": "",
           "url": "https://asdreams.org/journal/issues/asdj12-1.htm", "checked": True},
    "S2": {"authors": "Schredl, M.", "year": 2025,
           "title": "Measuring dream recall frequency with questionnaire scales and diaries: reliability and validity",
           "journal": "International Journal of Dream Research", "doi": "",
           "url": "https://heibib.ub.uni-heidelberg.de/search/Record/1942671954", "checked": True},
    "S3": {"authors": "Halliday, G.; Redfering, D. L. & Keller, J. N.", "year": "1992; 1974",
           "title": "Encouragement alone raises dream recall (studies cited in the International Journal of Dream Research)",
           "journal": "", "doi": "",
           "url": "https://journals.ub.uni-heidelberg.de/index.php/IJoDR/article/view/9963", "checked": True},
    "S4": {"authors": "Barrett, D.", "year": 1995, "title": "Using hypnosis to work with dreams",
           "journal": "Self & Society, 23(4)", "doi": "10.1080/03060497.1995.11085559",
           "url": "https://cdn.ahpweb.org/AHPb/self-and-society/23_04/RSEL_A_11085559_O.pdf", "checked": True},
    "S5": {"authors": "Stumbrys, T., Erlacher, D., Schädlich, M. & Schredl, M.", "year": 2012,
           "title": "Induction of lucid dreams: A systematic review of evidence",
           "journal": "Consciousness and Cognition, 21(3), 1456–1475", "doi": "10.1016/j.concog.2012.07.003",
           "url": "https://pubmed.ncbi.nlm.nih.gov/22841958/", "checked": True},
    "S6": {"authors": "Tan, S. & Fan, J.", "year": 2023,
           "title": "A systematic review of new empirical data on lucid dream induction techniques",
           "journal": "Journal of Sleep Research, 32(3), e13786", "doi": "",
           "url": "https://pubmed.ncbi.nlm.nih.gov/36408823/", "checked": True},
    "S7": {"authors": "Aspy, D. J., Delfabbro, P., Proeve, M. & Mohr, P.", "year": 2020,
           "title": "Findings from the International Lucid Dream Induction Study",
           "journal": "Frontiers in Psychology, 11, 1746", "doi": "10.3389/fpsyg.2020.01746",
           "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7379166", "checked": True},
    "S8": {"authors": "LaBerge, S.", "year": 1980,
           "title": "Lucid dreaming as a learnable skill: A case study",
           "journal": "Perceptual and Motor Skills, 51(3), 1039–1042", "doi": "", "url": "",
           "checked": True},
    "S9": {"authors": "Aspy, D. J., Delfabbro, P., Proeve, M. & Mohr, P.", "year": 2017,
           "title": "Reality testing and the mnemonic induction of lucid dreams: Findings from the "
                    "National Australian Lucid Dream Induction Study",
           "journal": "Dreaming, 27(3), 206–231", "doi": "10.1037/drm0000059", "url": "", "checked": True},
    "S10": {"authors": "Dane, J. R.", "year": 1984,
            "title": "A comparison of waking instruction and posthypnotic suggestion for lucid dream "
                     "induction (dissertation summary)",
            "journal": "Lucidity Letter", "doi": "",
            "url": "https://journals.macewan.ca/lucidity/article/view/444", "checked": True},
    "S11": {"authors": "Peters, E., Erlacher, D., Müller, F. & Schredl, M.", "year": 2023,
            "title": "Using hypnotic enhancement with auditory suggestion for lucid dream induction",
            "journal": "Somnologie, 27(3), 198–205", "doi": "10.1007/s11818-023-00414-7",
            "url": "https://boris.unibe.ch/185974", "checked": True},
    "S12": {"authors": "Carr, M., Konkoly, K., Mallett, R., Edwards, C., Appel, K. & Blagrove, M.", "year": 2023,
            "title": "Combining presleep cognitive training and REM-sleep stimulation in a laboratory "
                     "morning nap for lucid dream induction",
            "journal": "Psychology of Consciousness, 10(4), 413–430", "doi": "10.1037/cns0000227",
            "url": "https://cronfa.swan.ac.uk/Record/cronfa53997", "checked": True},
    "S13": {"authors": "Baird, B., Mota-Rolim, S. A. & Dresler, M.", "year": 2019,
            "title": "The cognitive neuroscience of lucid dreaming",
            "journal": "Neuroscience & Biobehavioral Reviews, 100, 305–323",
            "doi": "10.1016/j.neubiorev.2019.03.008",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6451677", "checked": True},
    "S14": {"authors": "Saunders, D. T., Roe, C. A., Smith, G. & Clegg, H.", "year": 2016,
            "title": "Lucid dreaming incidence: A quality effects meta-analysis of 50 years of research",
            "journal": "Consciousness and Cognition, 43", "doi": "",
            "url": "https://nectar.northampton.ac.uk/id/eprint/9185/", "checked": True},
    "S15": {"authors": "Konkoly, K. R., Whitmore, N. W., Mallett, R., Mazurek, C. Y. & Paller, K. A.", "year": 2024,
            "title": "Provoking lucid dreams at home with sensory cues paired with pre-sleep cognitive training",
            "journal": "Consciousness and Cognition", "doi": "",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11542932", "checked": True},
    "S16": {"authors": "Vallat, R. & Ruby, P. M.", "year": 2019,
            "title": "Is it a good idea to cultivate lucid dreaming?",
            "journal": "Frontiers in Psychology, 10, 2585", "doi": "10.3389/fpsyg.2019.02585",
            "url": "https://www.frontiersin.org/articles/10.3389/fpsyg.2019.02585/full", "checked": True},
    "S17": {"authors": "Aviram, L. & Soffer-Dudek, N.", "year": 2018,
            "title": "Lucid dreaming: Intensity, but not frequency, is inversely related to psychopathology",
            "journal": "Frontiers in Psychology, 9, 384", "doi": "10.3389/fpsyg.2018.00384",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5875414", "checked": True},
    "S18": {"authors": "Soffer-Dudek, N.", "year": 2020,
            "title": "Are lucid dreams good for us? Are we asking the right question?",
            "journal": "Frontiers in Neuroscience, 13, 1423", "doi": "",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6993576", "checked": True},
    "S19": {"authors": "de Macêdo, T. C. F. et al.", "year": 2019,
            "title": "My dream, my rules: Can lucid dreaming treat nightmares?",
            "journal": "Frontiers in Psychology, 10, 2618", "doi": "10.3389/fpsyg.2019.02618",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6902039", "checked": True},
    # S20: RESEARCH.md has only press coverage for it so far (no journal record or DOI),
    # so it carries no link until that is found; no page may cite it before then.
    "S20": {"authors": "Stumbrys, T.", "year": 2023,
            "title": "Dispelling the shadows of the lucid night: An exploration of potential adverse "
                     "effects of lucid dreaming",
            "journal": "Psychology of Consciousness: Theory, Research, and Practice", "doi": "", "url": "",
            "checked": True},
    "S21": {"authors": "Denis, D. & Poerio, G. L.", "year": 2017,
            "title": "Terror and bliss? Commonalities and distinctions between sleep paralysis, lucid "
                     "dreaming, and their associations with waking life experiences",
            "journal": "Journal of Sleep Research, 26(1), 38–47", "doi": "",
            "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5245115", "checked": True},
    "S22": {"authors": "", "year": 2023,
            "title": "Sleep paralysis and lucid dreaming — between waking and dreaming: A review about "
                     "two extraordinary states",
            "journal": "Journal of Clinical Medicine", "doi": "",
            "url": "https://pubmed.ncbi.nlm.nih.gov/37240545/", "checked": True},
}
for _id, _src in SOURCES.items():
    _src["id"] = _id


def sources(*ids):
    """A guide's `sources` field: the dossier entries it cites, numbered on the page in
    this order."""
    return [SOURCES[i] for i in ids]


GUIDES += ["dreams_hub", "remember_dreams", "what_is_lucid", "lucid_safe",
           "dream_journal", "mild", "wbtb", "ssild", "reality_checks", "hypnosis_lucid",
           "tlr", "lucid_risks"]

LUCID_CHILDREN = ["mild", "wbtb", "ssild", "reality_checks", "hypnosis_lucid", "tlr"]

EN["ui"]["level_labels"] = {"beginner": "Beginner", "advanced": "In depth"}
EN["ui"]["paths_title"] = "Where do you want to start?"
EN["ui"]["go_further_title"] = "Go further"
EN["ui"]["sources_title"] = "Sources"
EN["ui"]["safety_box"] = {
    "title": "Before you train for lucid dreams",
    "lines": [
        "Training often means waking in the night, which costs sleep: two or three nights a week at "
        "most, never if you work night shifts or before a day when you must drive early or be fully alert.",
        "Don't start, or stop, if you have had psychosis or episodes where it was hard to tell what was "
        "real, if you have nightmares after a traumatic event, if you are dealing with insomnia, or if "
        "sleep paralysis frightens you.",
        "Stop and talk to a professional if dreams start to feel hard to tell apart from waking life, if "
        "your sleep gets worse, or if the practice makes you anxious.",
    ],
    "guide": "lucid_safe",
    "link": "Is lucid dreaming safe? The full answer",
}

FR["ui"]["level_labels"] = {"beginner": "Débutant", "advanced": "Approfondi"}
FR["ui"]["paths_title"] = "Par où voulez-vous commencer ?"
FR["ui"]["go_further_title"] = "Pour aller plus loin"
FR["ui"]["sources_title"] = "Sources"
FR["ui"]["safety_box"] = {
    "title": "Avant de vous entraîner au rêve lucide",
    "lines": [
        "S'entraîner demande souvent de se réveiller la nuit, ce qui coûte du sommeil : deux ou trois "
        "nuits par semaine au plus, jamais si vous travaillez de nuit, ni avant une journée où vous devez "
        "conduire tôt ou être pleinement alerte.",
        "Ne commencez pas, ou arrêtez, si vous avez vécu un épisode psychotique ou des moments où il était "
        "difficile de savoir ce qui était réel, si vous faites des cauchemars après un événement "
        "traumatique, si vous traversez une période d'insomnie, ou si la paralysie du sommeil vous fait peur.",
        "Arrêtez et parlez-en à un professionnel si vos rêves deviennent difficiles à distinguer de la vie "
        "éveillée, si votre sommeil se dégrade ou si la pratique vous rend anxieux.",
    ],
    "guide": "lucid_safe",
    "link": "Le rêve lucide est-il dangereux ? La réponse complète",
}

# Until the dream sessions ship (phase 1 in the app), the call to action points to the
# Sleep theme. Switch these two when they do (SITE_GUIDES.md, "Order" step 6).
DREAMS_CTA = {
    "en": {"title": "Dream sessions are coming to Onira",
           "body": "Dream sessions are coming to Onira. Meanwhile, the [Sleep sessions](/hypnosis/sleep/) "
                   "help you fall asleep calmly."},
    "fr": {"title": "Des séances consacrées aux rêves arrivent dans Onira",
           "body": "Des séances consacrées aux rêves arrivent bientôt dans Onira. En attendant, les "
                   "[séances Sommeil](/fr/hypnose/sommeil/) vous aident à vous endormir calmement."},
}

EN["guides"]["dreams_hub"] = {
    "slug": "remember-dreams-and-lucid-dreaming",
    "nav": "Dreams: where to start",
    "card": "Remembering your dreams and lucid dreaming, from the first morning to what the research says.",
    "title": "Remember Your Dreams and Lucid Dreaming | Onira",
    "desc": "Where to start with remembering your dreams and lucid dreaming: what works, what the "
            "research says, and when to be careful. Plain answers, with sources.",
    "h1": "Remember your dreams and lucid dreaming: where to start",
    "lede": "Three questions bring most people here: how to remember dreams at all, whether lucid "
            "dreaming can be learned, and whether it is safe. This page sends you to the right answer "
            "for each, and says what the research supports.",
    "answer": "Everyone dreams; what differs is how much survives waking, and remembering takes only a "
              "little attention each morning. Lucid dreaming, knowing you are dreaming while the dream "
              "goes on, is a skill some people learn with practice over weeks. It is never a guarantee: "
              "no technique works reliably for everyone {S5}. Start with remembering your dreams; "
              "everything else builds on it.",
    "level": "beginner",
    "children": ["remember_dreams", "what_is_lucid", "lucid_safe"],
    "safety_box": True,
    "sources": sources("S5", "S6", "S7", "S11", "S14"),
    "cta": DREAMS_CTA["en"],
    "sections": [
        ("What a lucid dream is",
         ["A lucid dream is a dream in which you know you are dreaming while it is happening. "
          "Sometimes, not always, that comes with some say over what happens next. It is not "
          "daydreaming, which is mind-wandering while awake: you are asleep, and dreaming.",
          "It is not rare. About half of adults remember at least one lucid dream in their life, and "
          "about a quarter have one a month or more {S14}."],
         []),
        ("Why start with remembering",
         ["Remembering dreams is the plain, low-risk part, and it comes first for a practical reason: "
          "good dream recall was one of the things that predicted success with lucid dream techniques "
          "in the largest study so far {S7}. A dream you cannot remember is a dream you cannot "
          "recognise, then or later.",
          "Remembering dreams can also be enough on its own. Plenty of people only want to know what "
          "their nights are made of, and a few minutes each morning does that."],
         []),
        ("Which techniques have the best evidence",
         ["Reviews of the research agree on two points. Most studies are small and short, and no "
          "technique reliably produces lucid dreams in everyone {S5}. Among the techniques tested over "
          "the last decade, MILD (rehearsing the intention to notice you are dreaming, usually during a "
          "short awakening in the night) came out best {S6}.",
          "Reality checks during the day, the most common advice online, were among the weakest on "
          "their own {S7}. The page on [what a lucid dream is](/guides/what-is-a-lucid-dream/) goes "
          "through each technique and what to expect."],
         []),
        ("Where hypnosis fits",
         ["Hypnosis is a comfortable way to do three things these techniques ask for: relax at "
          "bedtime, set the intention clearly, and rehearse it in imagination. That is all it is "
          "claimed to do here. In the one strict laboratory test, adding hypnosis did not produce more "
          "lucid dreams than the same suggestion without it {S11}. If you are curious about the method "
          "itself, see [how to learn self-hypnosis](/guides/how-to-learn-self-hypnosis/)."],
         []),
    ],
    "faq": [
        ("Does everyone dream?",
         "Yes. What differs between people is how much of a dream survives waking, which depends "
         "mostly on attention and on the first seconds after you wake. People who say they never "
         "dream usually lose their dreams in those seconds."),
        ("Can anyone learn lucid dreaming?",
         "Many people can increase their chances with practice, especially once they remember their "
         "dreams well {S7}. No technique works reliably for everyone {S5}, so treat it as a skill to "
         "practise, not a result to expect on a given night."),
        ("Is a lucid dream the same as daydreaming?",
         "No. Daydreaming is mind-wandering while you are awake. A lucid dream happens during sleep: "
         "you are dreaming, and you know it."),
        ("Can hypnosis give me lucid dreams?",
         "It can help you relax, set the intention and rehearse it, which is what the best-studied "
         "technique asks for. It has not been shown to add anything beyond the technique itself {S11}, "
         "and Onira does not claim it does."),
        ("Is it safe?",
         "Remembering dreams has no known downside. Training for lucid dreams costs some sleep and is "
         "not for everyone: read [is lucid dreaming safe?](/guides/is-lucid-dreaming-safe/) before "
         "you practise at night."),
    ],
}

EN["guides"]["remember_dreams"] = {
    "slug": "how-to-remember-your-dreams",
    "nav": "Remembering your dreams",
    "card": "I want to remember my dreams: a four-step morning routine, and why a journal works.",
    "title": "How to Remember Your Dreams: A 4-Step Routine | Onira",
    "desc": "How to remember your dreams: set the intention at bedtime, stay still when you wake, "
            "replay the dream, write one word. And why a dream journal works.",
    "h1": "How to remember your dreams",
    "lede": "Everyone dreams. Remembering is mostly a matter of attention, and of what you do in the "
            "first minute after waking, which is why it usually gets easier with practice.",
    "answer": "Before you fall asleep, decide that you will remember your dreams. When you wake, stay "
              "still with your eyes closed and let the last image come back; follow it backwards, scene "
              "by scene, then write something down before you move or think about the day, even a single "
              "word. Do it every morning, including the mornings when nothing comes: keeping a dream "
              "diary raised recall in people who remembered few or some of their dreams {S1}.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": ["dream_journal"],
    "sources": sources("S1", "S2", "S3", "S4", "S7"),
    "cta": DREAMS_CTA["en"],
    "sections": [
        ("Why dreams fade so fast",
         ["Forgetting a dream does not mean you did not have one. What differs between people is how "
          "much of it survives waking. A dream is fragile in the first moments after you wake, and "
          "anything that pulls your attention elsewhere (an alarm, getting up, the first thought about "
          "the day) tends to push it out.",
          "That is why the first seconds matter more than anything you do later, and why the routine "
          "below is built around them."],
         []),
        ("The four-step morning routine",
         ["This is the standard advice in the dream-recall literature. It has not been tested step by "
          "step in a trial, but each step follows from why dreams fade."],
         ["Set the intention at bedtime. Tell yourself, simply, once or twice, that you will remember "
          "your dreams when you wake. In older studies, encouragement alone was enough to raise "
          "recall {S3}.",
          "When you wake, don't move. Keep your eyes closed and your body still: moving, opening your "
          "eyes and reaching for the phone are the moments when dreams slip away.",
          "Let the last image come back, then follow it backwards. Start from what you were seeing or "
          "feeling just before waking, and ask what came before that, and before that.",
          "Write before anything else. A keyword, a sentence, a feeling, on paper or on your phone, "
          "before you look at a single message. More details often come back while you write."]),
        ("Why a dream journal works",
         ["Writing every morning is the most reliable way to remember more. In a study of 285 people, "
          "keeping a dream diary for two weeks raised recall in those who remembered few or some "
          "dreams; in people who already remembered a lot, it did not add more {S1}. The same "
          "\"logbook effect\" was seen again over four weeks {S2}.",
          "The effect tends to fade when motivation drops after the first week {S2}, so make it "
          "effortless: a notebook and a pen by the bed, or one note on your phone, a few lines, no "
          "pressure to write well."],
         []),
        ("What if nothing comes back?",
         ["Write \"no dream\" and the date anyway. It sounds pointless, but it keeps the habit and the "
          "attention going, which is what the journal effect rests on. Fragments count: a colour, a "
          "place, a mood, a face.",
          "People who remember little to begin with are the ones who tend to gain the most from a "
          "journal {S1}, so a blank first week is not a sign that it will not work for you."],
         []),
        ("Can hypnosis help you remember dreams?",
         ["It can be a comfortable way to do the first step: relax at bedtime and set the intention "
          "clearly. Hypnotic suggestions to remember dreams have been used in clinical practice, "
          "including with people who rarely recall them {S4}.",
          "That is clinical experience, not a controlled trial, so take hypnosis as a pleasant way to "
          "set the intention rather than as a proven extra."],
         []),
    ],
    "faq": [
        ("How long does it take to start remembering dreams?",
         "There is no fixed timeline. In the diary study, recall rose over two weeks of daily notes in "
         "people who remembered few or some dreams {S1}. If you already remember your dreams most "
         "mornings, a journal may not add more."),
        ("Is it normal never to remember dreams?",
         "It is common, and it does not mean you do not dream. It usually means little of the dream "
         "survives the first moments after waking, which is exactly what the morning routine and the "
         "journal work on."),
        ("Paper or phone?",
         "Whichever you will use with the least effort. A phone is handy; just write the dream before "
         "opening messages or the news, since anything that pulls your attention to the day can push "
         "the dream out."),
        ("Is remembering dreams the first step to lucid dreaming?",
         "Yes. Good dream recall was one of the things that predicted success with lucid dream "
         "techniques in the largest study so far {S7}. See [what a lucid dream is](/guides/what-is-a-lucid-dream/)."),
        ("Does remembering dreams have any downside?",
         "None is known. It is different from training for lucid dreams, which involves waking in the "
         "night and [has costs for some people](/guides/is-lucid-dreaming-safe/)."),
    ],
}

EN["guides"]["what_is_lucid"] = {
    "slug": "what-is-a-lucid-dream",
    "nav": "What is a lucid dream?",
    "card": "I want to try lucid dreaming: what it is, who has it, and which techniques have evidence.",
    "title": "What Is a Lucid Dream, and Can Anyone Learn It? | Onira",
    "desc": "A lucid dream is knowing you are dreaming while you dream. How common it is, what it "
            "feels like, which techniques have evidence and what to expect.",
    "h1": "What is a lucid dream, and can anyone learn it?",
    "lede": "A plain explanation of lucid dreaming: what it is, how many people have them, and what the "
            "research says about learning to have more.",
    "answer": "A lucid dream is a dream in which you know you are dreaming while it is still going on. "
              "About half of adults have had at least one, and about a quarter have one a month or more "
              "{S14}. Many people can increase their chances with practice; the best-studied technique, "
              "MILD, is usually practised during a short awakening in the night {S6, S7}. Expect weeks "
              "rather than nights, and no guarantee: no technique works reliably for everyone {S5}.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": LUCID_CHILDREN,
    "safety_box": True,
    "sources": sources("S14", "S6", "S7", "S5", "S13", "S19", "S9", "S12", "S11"),
    "cta": DREAMS_CTA["en"],
    "sections": [
        ("What it feels like",
         ["Usually something odd in the dream gives it away: a place that makes no sense, a person who "
          "could not be there, a text that changes when you read it again. Then comes the realisation: "
          "this is a dream. Sometimes, not always, that comes with some say over what happens next "
          "{S14}; often you simply carry on, aware.",
          "People who practise also report false awakenings: dreaming that you woke up, got up and "
          "started the day, before waking for real."],
         []),
        ("What people use it for",
         ["People use lucid dreams to enjoy the dream, to rehearse a movement or a skill, or to explore "
          "an idea {S13}. Research on these uses exists but is early, so read them as what people do "
          "with lucid dreams rather than as proven benefits.",
          "Lucid dreaming is also studied as a way to treat nightmares, but that evidence is scarce and "
          "inconsistent {S19}. Recurring nightmares deserve a doctor or a sleep specialist, not a "
          "technique from a website."],
         []),
        ("How people learn it",
         ["Most techniques combine two things: a stronger habit of noticing that you are dreaming, and "
          "a moment in the night when you are likely to dream. The main ones, and what the research "
          "says about each:"],
         ["MILD (Mnemonic Induction of Lucid Dreams). After waking in the night, you recall the dream "
          "you just left, repeat an intention such as \"next time I'm dreaming, I will remember that "
          "I'm dreaming\", and imagine yourself back in that dream, realising it is one. It came out "
          "best in a review of the last decade's studies {S6}.",
          "Wake back to bed (WBTB). You wake after about five hours of sleep, stay up briefly, then go "
          "back to bed and practise MILD or SSILD. Dreaming sleep (REM) periods are longer later in "
          "the night, which is why this timing helps {S7}. It costs some sleep.",
          "SSILD (Senses Initiated Lucid Dream). After a night awakening, you move your attention "
          "through sight, hearing and body sensations in a few slow cycles, then let go into sleep. In "
          "the largest study it worked about as well as MILD {S7}.",
          "Reality checks. Checking several times a day whether you are dreaming, for example by "
          "reading a text twice. Very popular online, and among the weakest on their own {S7, S9}; they "
          "may help as part of a combined practice.",
          "Sound cues during sleep. A sound learned before sleep is played softly during the night, so "
          "that you recognise it inside the dream. Promising in recent laboratory work {S12}, still "
          "experimental."]),
        ("Does hypnosis help?",
         ["Hypnosis is a comfortable way to relax, set the intention and rehearse it, which is what "
          "MILD asks for. But in the one strict laboratory test, adding hypnosis did not produce more "
          "lucid dreams than the same suggestion without it {S11}. So hypnosis is a pleasant way to do "
          "the technique, not a shortcut, and Onira does not claim otherwise."],
         []),
        ("What to expect",
         ["Expect weeks of practice, not a lucid dream tonight. The largest study tested one week of "
          "practice: in the group that combined reality checks, a night awakening and MILD, lucid "
          "dreams were reported on 17.4 % of nights in the practice week, against 9.4 % in the week "
          "before {S7}.",
          "In that study, the people who fell asleep quickly after the technique did best, and so did "
          "those who already remembered their dreams well {S7}. So the most useful first step is often "
          "the plainest one: [learn to remember your dreams](/guides/how-to-remember-your-dreams/)."],
         []),
    ],
    "faq": [
        ("Are lucid dreams real?",
         "Yes. They are studied in sleep laboratories, where a lucid dream can be confirmed by a signal "
         "the sleeper makes from inside the dream {S12}, and they have their own neuroscience "
         "literature {S13}."),
        ("Can anyone learn to lucid dream?",
         "Many people can increase their chances with practice, especially with good dream recall and "
         "a technique such as MILD. No technique works reliably for everyone {S5}, so it is a skill to "
         "practise, not a result to expect."),
        ("How long does it take?",
         "Nobody can give a reliable timeline: the largest study tested a single week of practice {S7}, "
         "and most studies are small {S5}. Treat any promise of a lucid dream \"tonight\" or \"in three "
         "nights\" as marketing."),
        ("Do I have to wake up in the night?",
         "Not necessarily, but the best-supported techniques are practised during a short night "
         "awakening {S7}. That costs sleep, so keep it to two or three nights a week, and skip it if you "
         "are dealing with insomnia."),
        ("Is it dangerous?",
         "For most people, lucid dreams themselves seem harmless. Deliberately training for them costs "
         "sleep and is not advised for everyone: see [is lucid dreaming safe?](/guides/is-lucid-dreaming-safe/)."),
    ],
}

EN["guides"]["lucid_safe"] = {
    "slug": "is-lucid-dreaming-safe",
    "nav": "Is lucid dreaming safe?",
    "card": "Is it safe? Who should not train for lucid dreams, sleep paralysis, and when to stop.",
    "title": "Is Lucid Dreaming Safe? Who Should Not Try | Onira",
    "desc": "Remembering dreams has no known downside. Training for lucid dreams costs sleep and is "
            "not for everyone: who should not, sleep paralysis, when to stop.",
    "h1": "Is lucid dreaming safe?",
    "lede": "The short version: remembering dreams is fine for everyone, lucid dreams themselves seem "
            "harmless for most people, and deliberately training for them has real costs for some.",
    "answer": "Remembering your dreams has no known downside, and lucid dreaming itself seems harmless "
              "for most people. Deliberately training for it is different: the usual techniques wake you "
              "in the night, which costs sleep {S16}, and deliberate induction has been linked with more "
              "dissociation in some people {S17}. Don't train if you have had psychosis or episodes "
              "where it was hard to tell what was real, nightmares after a traumatic event, insomnia "
              "right now, or sleep paralysis that frightens you.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": ["lucid_risks"],
    "sources": sources("S16", "S17", "S19", "S21"),
    "cta": DREAMS_CTA["en"],
    "sections": [
        ("Remembering and training are two different things",
         ["Remembering dreams means paying attention in the morning and writing a few lines. No risk "
          "has been found in that.",
          "Training for lucid dreams usually adds a night awakening a few times a week and a practice "
          "before going back to sleep. That is where the costs are, and they are the subject of the "
          "rest of this page."],
         []),
        ("What the research says",
         ["Night awakenings fragment sleep by design, and sleep researchers have warned that the "
          "attention paid to the benefits of lucid dreaming has neglected that cost {S16}.",
          "In a study that followed people over two months, deliberate attempts to induce lucid dreams "
          "predicted a rise in dissociation (feeling detached from yourself or your surroundings) and "
          "schizotypy (a tendency towards unusual perceptions and beliefs). How often people had lucid "
          "dreams was not itself linked to psychological problems {S17}. These are early findings, not "
          "a verdict, but they are enough to be careful."],
         []),
        ("Who should not train for lucid dreams",
         ["Don't start lucid dream training, or stop it, if you:"],
         ["have had psychosis, or episodes where it was hard to tell what was real (dissociation, "
          "derealisation), or are followed for one of these;",
          "have nightmares linked to a traumatic event (post-traumatic nightmares): these deserve a "
          "professional, and lucid dreaming therapy for nightmares is still experimental {S19};",
          "currently have insomnia, or are following Onira's Sleep journey for it: night awakenings "
          "work against what you are trying to rebuild;",
          "have frequent sleep paralysis that frightens you;",
          "work night shifts, or have to drive or be fully alert early the morning after a night "
          "awakening."]),
        ("Sleep paralysis, calmly",
         ["Sleep paralysis is waking up in your mind while your body is still in the stillness of "
          "dreaming sleep, sometimes with vivid and frightening images. It is linked with lucid "
          "dreaming: people who report more of one tend to report more of the other {S21}. It passes "
          "on its own, and focusing on a small movement, a finger or a toe, or on a sound in the room "
          "can help it end.",
          "That last piece of advice is common practice, not trial evidence. If episodes are frequent "
          "or frighten you, talk to a doctor."],
         []),
        ("When to stop",
         ["Stop, and talk to a professional, if dreams start to feel hard to tell apart from waking "
          "life, if your sleep gets worse, or if the practice makes you anxious. Stopping is simple: "
          "drop the night awakenings, and keep the morning journal if you enjoy it.",
          "These cautions are drawn from the research, not medical criteria; if in doubt, ask your "
          "doctor. And substances sold to bring on lucid dreams are medical territory: talk to a "
          "doctor; they are not something Onira offers."],
         []),
    ],
    "faq": [
        ("Is lucid dreaming bad for your sleep?",
         "Lucid dreams themselves are not known to harm sleep. Training methods that wake you in the "
         "night do cost sleep {S16}: keep them to two or three nights a week, and never before a day "
         "when you must drive early or be fully alert."),
        ("Can lucid dreaming cause sleep paralysis?",
         "The two are linked: people who report more of one tend to report more of the other {S21}. A "
         "link does not prove that one causes the other, but if sleep paralysis frightens you, it is a "
         "good reason not to train."),
        ("Is remembering dreams safe?",
         "Yes. No downside has been found to paying attention to your dreams and writing them down. The "
         "cautions on this page are about training for lucid dreams."),
        ("Can lucid dreaming help with nightmares?",
         "It is being studied, but the evidence is scarce and inconsistent {S19}. Recurring nightmares, "
         "especially after a traumatic event, deserve a doctor or a sleep specialist."),
        ("What about supplements for lucid dreams?",
         "Substances are medical territory. Talk to a doctor; they are not something Onira offers."),
    ],
}

FR["guides"]["dreams_hub"] = {
    "slug": "se-souvenir-de-ses-reves-et-reve-lucide",
    "nav": "Rêves : par où commencer",
    "card": "Se souvenir de ses rêves et le rêve lucide, du premier matin à ce que dit la recherche.",
    "title": "Se souvenir de ses rêves et rêve lucide | Onira",
    "desc": "Par où commencer pour se souvenir de ses rêves et s'entraîner au rêve lucide : ce qui "
            "marche, ce que dit la recherche, les précautions. Avec les sources.",
    "h1": "Se souvenir de ses rêves et rêve lucide : par où commencer",
    "lede": "Trois questions amènent la plupart des gens ici : comment se souvenir de ses rêves, si le "
            "rêve lucide s'apprend, et si c'est sans danger. Cette page vous oriente vers la bonne "
            "réponse et dit ce que la recherche permet d'affirmer.",
    "answer": "Tout le monde rêve ; ce qui change d'une personne à l'autre, c'est ce qui reste au réveil, "
              "et s'en souvenir demande seulement un peu d'attention chaque matin. Le rêve lucide, "
              "savoir que l'on rêve pendant le rêve, s'apprend chez certaines personnes, avec des "
              "semaines d'entraînement. Ce n'est jamais garanti : aucune technique ne fonctionne à coup "
              "sûr pour tout le monde {S5}. Commencez par vous souvenir de vos rêves ; tout le reste "
              "repose là-dessus.",
    "level": "beginner",
    "children": ["remember_dreams", "what_is_lucid", "lucid_safe"],
    "safety_box": True,
    "sources": sources("S5", "S6", "S7", "S11", "S14"),
    "cta": DREAMS_CTA["fr"],
    "sections": [
        ("De quoi parle-t-on",
         ["Un rêve lucide est un rêve pendant lequel vous savez que vous rêvez. Parfois, pas toujours, "
          "vous avez alors une certaine prise sur la suite du rêve.",
          "Attention au vocabulaire : « rêver éveillé » veut souvent dire rêvasser, laisser son esprit "
          "vagabonder en pleine journée. Ici, il s'agit de savoir que l'on rêve pendant que l'on rêve, "
          "en dormant.",
          "Ce n'est pas si rare : environ la moitié des adultes se souviennent d'au moins un rêve "
          "lucide dans leur vie, et environ un quart en font un par mois ou plus {S14}."],
         []),
        ("Pourquoi commencer par le souvenir",
         ["Se souvenir de ses rêves est la partie simple et sans risque, et elle vient en premier pour "
          "une raison pratique : dans la plus grande étude menée à ce jour, un bon souvenir des rêves "
          "faisait partie de ce qui prédisait la réussite des techniques de rêve lucide {S7}. Un rêve "
          "dont on ne se souvient pas est un rêve que l'on ne peut pas reconnaître.",
          "Et le souvenir peut suffire. Beaucoup de gens veulent simplement savoir de quoi leurs nuits "
          "sont faites ; quelques minutes chaque matin y suffisent."],
         []),
        ("Les techniques qui ont le plus de preuves",
         ["Les synthèses de la recherche s'accordent sur deux points. La plupart des études sont "
          "petites et courtes, et aucune technique ne produit de rêves lucides de façon fiable chez "
          "tout le monde {S5}. Parmi les techniques évaluées ces dix dernières années, la MILD "
          "(répéter l'intention de remarquer que l'on rêve, en général pendant un bref réveil "
          "nocturne) arrive en tête {S6}.",
          "Les tests de réalité dans la journée, le conseil le plus répandu sur internet, font partie "
          "des moins efficaces lorsqu'ils sont pratiqués seuls {S7}. La page "
          "[qu'est-ce qu'un rêve lucide](/fr/guides/qu-est-ce-qu-un-reve-lucide/) passe en revue chaque "
          "technique et ce qu'on peut en attendre."],
         []),
        ("La place de l'hypnose",
         ["L'hypnose est une façon confortable de faire trois choses que demandent ces techniques : se "
          "détendre au coucher, poser clairement l'intention et la répéter en imagination. Nous ne lui "
          "prêtons rien de plus. Dans le seul test de laboratoire rigoureux, ajouter l'hypnose n'a pas "
          "donné plus de rêves lucides que la même suggestion sans hypnose {S11}. Pour la méthode "
          "elle-même, voir [apprendre l'auto-hypnose](/fr/guides/apprendre-l-auto-hypnose/)."],
         []),
    ],
    "faq": [
        ("Tout le monde rêve-t-il ?",
         "Oui. Ce qui change d'une personne à l'autre, c'est ce qui reste du rêve au réveil, et cela "
         "dépend surtout de l'attention et des premières secondes après le réveil. Les personnes qui "
         "disent ne jamais rêver perdent en général leurs rêves dans ces secondes-là."),
        ("Tout le monde peut-il apprendre le rêve lucide ?",
         "Beaucoup de gens peuvent augmenter leurs chances en s'entraînant, surtout une fois qu'ils se "
         "souviennent bien de leurs rêves {S7}. Aucune technique ne marche à coup sûr pour tout le "
         "monde {S5} : c'est une pratique, pas un résultat à attendre telle ou telle nuit."),
        ("« Rêver éveillé », c'est la même chose ?",
         "Pas forcément. Dans le langage courant, rêver éveillé, c'est rêvasser, l'esprit qui vagabonde "
         "en pleine journée. Le rêve lucide a lieu pendant le sommeil : vous rêvez, et vous le savez."),
        ("L'hypnose peut-elle me donner des rêves lucides ?",
         "Elle peut vous aider à vous détendre, à poser l'intention et à la répéter, ce que demande la "
         "technique la mieux étudiée. Il n'a pas été montré qu'elle apporte quelque chose de plus que la "
         "technique elle-même {S11}, et Onira ne le prétend pas."),
        ("Est-ce dangereux ?",
         "Se souvenir de ses rêves n'a pas d'inconvénient connu. S'entraîner au rêve lucide coûte un "
         "peu de sommeil et ne convient pas à tout le monde : lisez "
         "[le rêve lucide est-il dangereux ?](/fr/guides/le-reve-lucide-est-il-dangereux/) avant toute "
         "pratique de nuit."),
    ],
}

FR["guides"]["remember_dreams"] = {
    "slug": "comment-se-souvenir-de-ses-reves",
    "nav": "Se souvenir de ses rêves",
    "card": "Je veux me souvenir de mes rêves : une routine du matin en quatre gestes, et pourquoi le "
            "journal marche.",
    "title": "Comment se souvenir de ses rêves : la méthode | Onira",
    "desc": "Comment se souvenir de ses rêves : poser l'intention au coucher, rester immobile au réveil, "
            "remonter le rêve, noter un mot. Pourquoi le journal marche.",
    "h1": "Comment se souvenir de ses rêves",
    "lede": "Tout le monde rêve. S'en souvenir est surtout une affaire d'attention, et de ce que vous "
            "faites dans la première minute après le réveil : c'est pour cela que cela s'améliore en "
            "général avec un peu de pratique.",
    "answer": "Avant de vous endormir, décidez que vous vous souviendrez de vos rêves. Au réveil, restez "
              "immobile, les yeux fermés, et laissez revenir la dernière image ; remontez le fil, scène "
              "après scène, puis notez quelque chose avant de bouger ou de penser à la journée, ne "
              "serait-ce qu'un mot. Faites-le chaque matin, y compris quand rien ne revient : tenir un "
              "journal de rêves a augmenté le souvenir chez les personnes qui se rappelaient peu ou "
              "moyennement leurs rêves {S1}.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": ["dream_journal"],
    "sources": sources("S1", "S2", "S3", "S4", "S7"),
    "cta": DREAMS_CTA["fr"],
    "sections": [
        ("Pourquoi les rêves s'effacent si vite",
         ["Oublier un rêve ne veut pas dire que vous n'avez pas rêvé. Ce qui varie d'une personne à "
          "l'autre, c'est la part du rêve qui survit au réveil. Dans les premiers instants, le rêve est "
          "fragile, et tout ce qui détourne l'attention (le réveil qui sonne, le fait de se lever, la "
          "première pensée pour la journée) a tendance à l'effacer.",
          "C'est pour cela que les premières secondes comptent plus que tout ce que vous ferez ensuite, "
          "et que la routine ci-dessous est construite autour d'elles."],
         []),
        ("La routine du matin en quatre gestes",
         ["Ce sont les conseils habituels de la littérature sur le souvenir des rêves. Ils n'ont pas été "
          "testés un par un dans un essai, mais chacun découle de la façon dont les rêves s'effacent."],
         ["Posez l'intention au coucher. Dites-vous simplement, une ou deux fois, que vous vous "
          "souviendrez de vos rêves au réveil. Dans des études plus anciennes, de simples "
          "encouragements suffisaient à augmenter le souvenir {S3}.",
          "Au réveil, ne bougez pas. Gardez les yeux fermés et le corps immobile : bouger, ouvrir les "
          "yeux, attraper le téléphone, c'est le moment où le rêve file.",
          "Laissez revenir la dernière image, puis remontez le fil. Partez de ce que vous voyiez ou "
          "ressentiez juste avant le réveil, et demandez-vous ce qui venait avant, et encore avant.",
          "Notez avant tout le reste. Un mot-clé, une phrase, une impression, sur papier ou sur le "
          "téléphone, avant de regarder le moindre message. D'autres détails reviennent souvent en "
          "écrivant."]),
        ("Pourquoi le journal de rêves marche",
         ["Écrire chaque matin est le moyen le plus sûr de se souvenir davantage. Dans une étude menée "
          "auprès de 285 personnes, tenir un journal de rêves pendant deux semaines a augmenté le "
          "souvenir chez celles qui se rappelaient peu ou moyennement leurs rêves ; chez celles qui "
          "s'en souvenaient déjà beaucoup, il n'a rien ajouté {S1}. Ce même « effet carnet » a été "
          "retrouvé sur quatre semaines {S2}.",
          "L'effet a tendance à s'estomper quand la motivation baisse après la première semaine {S2} : "
          "rendez-le donc facile. Un carnet et un stylo à côté du lit, ou une note dans le téléphone, "
          "quelques lignes, sans chercher à bien écrire."],
         []),
        ("Et si rien ne revient ?",
         ["Notez quand même « pas de rêve » et la date. Cela paraît inutile, mais cela entretient "
          "l'habitude et l'attention, et c'est sur elles que repose l'effet du journal. Les fragments "
          "comptent : une couleur, un lieu, une ambiance, un visage.",
          "Ce sont les personnes qui se souviennent peu au départ qui tendent à gagner le plus avec un "
          "journal {S1} : une première semaine blanche ne veut pas dire que cela ne marchera pas pour "
          "vous."],
         []),
        ("L'hypnose peut-elle aider à se souvenir de ses rêves ?",
         ["Elle peut être une façon agréable de faire le premier geste : se détendre au coucher et poser "
          "clairement l'intention. Des suggestions hypnotiques pour se souvenir des rêves sont utilisées "
          "en pratique clinique, y compris avec des personnes qui s'en souviennent rarement {S4}.",
          "Il s'agit d'expérience clinique, pas d'un essai contrôlé : voyez l'hypnose comme une manière "
          "agréable de poser l'intention, pas comme un plus démontré."],
         []),
    ],
    "faq": [
        ("Combien de temps faut-il pour commencer à se souvenir de ses rêves ?",
         "Il n'y a pas de délai fixe. Dans l'étude sur le journal, le souvenir a augmenté sur deux "
         "semaines de notes quotidiennes chez les personnes qui se rappelaient peu ou moyennement leurs "
         "rêves {S1}. Si vous vous en souvenez déjà presque chaque matin, un journal n'ajoutera "
         "peut-être pas grand-chose."),
        ("Est-ce normal de ne jamais se souvenir de ses rêves ?",
         "C'est fréquent, et cela ne veut pas dire que vous ne rêvez pas. En général, peu de choses du "
         "rêve survivent aux premiers instants du réveil, et c'est précisément sur ce moment que "
         "travaillent la routine du matin et le journal."),
        ("Carnet ou téléphone ?",
         "Celui que vous utiliserez avec le moins d'effort. Le téléphone est pratique ; écrivez "
         "simplement le rêve avant d'ouvrir vos messages ou les actualités, car tout ce qui ramène "
         "l'attention vers la journée peut effacer le rêve."),
        ("Se souvenir de ses rêves, est-ce la première étape vers le rêve lucide ?",
         "Oui. Un bon souvenir des rêves faisait partie de ce qui prédisait la réussite des techniques "
         "de rêve lucide dans la plus grande étude à ce jour {S7}. Voir "
         "[qu'est-ce qu'un rêve lucide](/fr/guides/qu-est-ce-qu-un-reve-lucide/)."),
        ("Se souvenir de ses rêves a-t-il des inconvénients ?",
         "Aucun n'est connu. C'est différent de l'entraînement au rêve lucide, qui demande de se "
         "réveiller la nuit et [a un coût pour certaines personnes](/fr/guides/le-reve-lucide-est-il-dangereux/)."),
    ],
}

FR["guides"]["what_is_lucid"] = {
    "slug": "qu-est-ce-qu-un-reve-lucide",
    "nav": "Qu'est-ce qu'un rêve lucide ?",
    "card": "Je veux essayer le rêve lucide : ce que c'est, qui en fait, et quelles techniques ont des "
            "preuves.",
    "title": "Qu'est-ce qu'un rêve lucide ? Peut-on l'apprendre ? | Onira",
    "desc": "Un rêve lucide, c'est savoir que l'on rêve pendant le rêve. Sa fréquence, ce qu'on y vit, "
            "les techniques qui ont des preuves et ce qu'on peut en attendre.",
    "h1": "Qu'est-ce qu'un rêve lucide, et peut-on apprendre à en faire ?",
    "lede": "Le rêve lucide expliqué simplement : ce que c'est, combien de personnes en font, et ce que "
            "dit la recherche sur l'entraînement pour en faire davantage.",
    "answer": "Un rêve lucide est un rêve pendant lequel vous savez que vous rêvez, alors qu'il continue. "
              "Environ la moitié des adultes en ont déjà fait au moins un, et environ un quart en font un "
              "par mois ou plus {S14}. Beaucoup de gens peuvent augmenter leurs chances en s'entraînant ; "
              "la technique la mieux étudiée, la MILD, se pratique en général pendant un bref réveil "
              "nocturne {S6, S7}. Comptez des semaines plutôt que des nuits, et sans garantie : aucune "
              "technique ne marche à coup sûr pour tout le monde {S5}.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": LUCID_CHILDREN,
    "safety_box": True,
    "sources": sources("S14", "S6", "S7", "S5", "S13", "S19", "S9", "S12", "S11"),
    "cta": DREAMS_CTA["fr"],
    "sections": [
        ("À quoi cela ressemble",
         ["En général, un détail étrange trahit le rêve : un lieu qui n'a pas de sens, une personne qui "
          "ne pourrait pas être là, un texte qui change quand on le relit. Puis vient la prise de "
          "conscience : je rêve. Parfois, pas toujours, vous avez alors une certaine prise sur la suite "
          "{S14} ; souvent, le rêve continue simplement, et vous le savez.",
          "Les personnes qui s'entraînent rapportent aussi des faux réveils : rêver que l'on se réveille, "
          "que l'on se lève et que la journée commence, avant de se réveiller pour de bon."],
         []),
        ("À quoi cela sert",
         ["On se sert du rêve lucide pour profiter du rêve, pour répéter un geste ou une compétence, ou "
          "pour explorer une idée {S13}. Ces usages sont étudiés, mais la recherche est encore jeune : "
          "voyez-les comme ce que les gens en font, pas comme des bienfaits démontrés.",
          "Le rêve lucide est aussi étudié comme traitement des cauchemars, mais les preuves restent "
          "rares et contradictoires {S19}. Des cauchemars à répétition méritent un médecin ou un "
          "spécialiste du sommeil, pas une technique trouvée sur internet."],
         []),
        ("Comment on s'y entraîne",
         ["La plupart des techniques combinent deux choses : une habitude plus forte de remarquer que "
          "l'on rêve, et un moment de la nuit où l'on a des chances de rêver. Les principales, et ce "
          "qu'en dit la recherche :"],
         ["La MILD (induction mnémonique du rêve lucide). Après un réveil nocturne, vous vous rappelez "
          "le rêve que vous venez de quitter, vous répétez une intention comme « la prochaine fois que je "
          "rêve, je me souviendrai que je rêve », et vous vous imaginez de retour dans ce rêve, en "
          "comprenant que c'en est un. C'est la technique arrivée en tête dans une synthèse des études "
          "des dix dernières années {S6}.",
          "Le réveil nocturne (WBTB, « wake back to bed »). Vous vous réveillez après environ cinq heures "
          "de sommeil, restez éveillé un court moment, puis vous recouchez en pratiquant la MILD ou la "
          "SSILD. Les phases de sommeil paradoxal, celles où l'on rêve le plus, sont plus longues en fin "
          "de nuit : d'où ce moment {S7}. Cela coûte du sommeil.",
          "La SSILD (rêve lucide initié par les sens). Après un réveil nocturne, vous faites passer votre "
          "attention par la vue, l'ouïe et les sensations du corps, en quelques cycles lents, puis vous "
          "lâchez prise et vous endormez. Dans la plus grande étude, elle a fait à peu près jeu égal "
          "avec la MILD {S7}.",
          "Les tests de réalité. Vérifier plusieurs fois par jour si l'on rêve, par exemple en relisant "
          "un texte. Très populaires sur internet, et parmi les moins efficaces pratiqués seuls {S7, S9} ; "
          "ils peuvent aider dans le cadre d'une pratique combinée.",
          "Les signaux sonores pendant le sommeil. Un son appris avant de dormir est rejoué doucement "
          "pendant la nuit, pour que vous le reconnaissiez dans le rêve. Prometteur dans des travaux de "
          "laboratoire récents {S12}, encore expérimental."]),
        ("Et l'hypnose ?",
         ["L'hypnose est une façon confortable de se détendre, de poser l'intention et de la répéter, ce "
          "que demande justement la MILD. Mais dans le seul test de laboratoire rigoureux, ajouter "
          "l'hypnose n'a pas donné plus de rêves lucides que la même suggestion sans hypnose {S11}. "
          "L'hypnose est donc une manière agréable de pratiquer la technique, pas un raccourci, et "
          "Onira ne prétend pas le contraire."],
         []),
        ("À quoi s'attendre",
         ["Comptez des semaines d'entraînement, pas un rêve lucide dès ce soir. La plus grande étude a "
          "testé une semaine de pratique : dans le groupe qui combinait tests de réalité, réveil "
          "nocturne et MILD, des rêves lucides ont été rapportés 17,4 % des nuits pendant la semaine "
          "d'entraînement, contre 9,4 % la semaine précédente {S7}.",
          "Dans cette étude, les personnes qui se rendormaient vite après la technique réussissaient le "
          "mieux, tout comme celles qui se souvenaient déjà bien de leurs rêves {S7}. Le premier pas le "
          "plus utile est donc souvent le plus simple : "
          "[apprendre à se souvenir de ses rêves](/fr/guides/comment-se-souvenir-de-ses-reves/)."],
         []),
    ],
    "faq": [
        ("Le rêve lucide existe-t-il vraiment ?",
         "Oui. Il est étudié en laboratoire du sommeil, où un rêve lucide peut être confirmé par un "
         "signal que le dormeur envoie depuis l'intérieur du rêve {S12}, et il a sa propre littérature "
         "en neurosciences {S13}."),
        ("Tout le monde peut-il apprendre à faire des rêves lucides ?",
         "Beaucoup de gens peuvent augmenter leurs chances en s'entraînant, surtout avec un bon souvenir "
         "des rêves et une technique comme la MILD. Aucune technique ne marche à coup sûr pour tout le "
         "monde {S5} : c'est une pratique, pas un résultat promis."),
        ("Combien de temps faut-il ?",
         "Personne ne peut donner de délai fiable : la plus grande étude n'a testé qu'une semaine de "
         "pratique {S7}, et la plupart des études sont petites {S5}. Méfiez-vous de toute promesse d'un "
         "rêve lucide « dès ce soir » ou « en trois nuits »."),
        ("Faut-il forcément se réveiller la nuit ?",
         "Pas forcément, mais les techniques les mieux étayées se pratiquent pendant un bref réveil "
         "nocturne {S7}. Cela coûte du sommeil : pas plus de deux ou trois nuits par semaine, et pas du "
         "tout si vous traversez une période d'insomnie."),
        ("Est-ce dangereux ?",
         "Pour la plupart des gens, les rêves lucides eux-mêmes semblent sans danger. S'y entraîner "
         "volontairement coûte du sommeil et ne convient pas à tout le monde : voir "
         "[le rêve lucide est-il dangereux ?](/fr/guides/le-reve-lucide-est-il-dangereux/)"),
    ],
}

FR["guides"]["lucid_safe"] = {
    "slug": "le-reve-lucide-est-il-dangereux",
    "nav": "Le rêve lucide est-il dangereux ?",
    "card": "Est-ce sans danger ? Qui doit s'abstenir, la paralysie du sommeil, et quand arrêter.",
    "title": "Le rêve lucide est-il dangereux ? Les précautions | Onira",
    "desc": "Se souvenir de ses rêves n'a pas d'inconvénient connu. S'entraîner au rêve lucide coûte du "
            "sommeil : qui doit s'abstenir, paralysie du sommeil, quand arrêter.",
    "h1": "Le rêve lucide est-il dangereux ?",
    "lede": "En bref : se souvenir de ses rêves convient à tout le monde, les rêves lucides eux-mêmes "
            "semblent sans danger pour la plupart des gens, et s'y entraîner volontairement a un vrai "
            "coût pour certaines personnes.",
    "answer": "Se souvenir de ses rêves n'a pas d'inconvénient connu, et le rêve lucide lui-même semble "
              "sans danger pour la plupart des gens. S'y entraîner volontairement, c'est autre chose : "
              "les techniques habituelles vous réveillent la nuit, ce qui coûte du sommeil {S16}, et "
              "l'induction volontaire a été associée à davantage de dissociation chez certaines "
              "personnes {S17}. Ne vous entraînez pas si vous avez vécu un épisode psychotique ou des "
              "moments où il était difficile de savoir ce qui était réel, si vous faites des cauchemars "
              "après un événement traumatique, si vous traversez une période d'insomnie, ou si la "
              "paralysie du sommeil vous fait peur.",
    "level": "beginner",
    "parent": "dreams_hub",
    "children": ["lucid_risks"],
    "sources": sources("S16", "S17", "S19", "S21"),
    "cta": DREAMS_CTA["fr"],
    "sections": [
        ("Se souvenir et s'entraîner : deux choses différentes",
         ["Se souvenir de ses rêves, c'est faire attention le matin et écrire quelques lignes. Aucun "
          "risque n'y a été trouvé.",
          "S'entraîner au rêve lucide ajoute en général un réveil nocturne quelques fois par semaine, et "
          "un exercice avant de se rendormir. C'est là que se trouve le coût, et c'est l'objet de la "
          "suite de cette page."],
         []),
        ("Ce que dit la recherche",
         ["Les réveils nocturnes fragmentent le sommeil, c'est leur principe même, et des chercheurs du "
          "sommeil ont souligné que l'intérêt pour les bienfaits du rêve lucide avait fait négliger ce "
          "coût {S16}.",
          "Dans une étude qui a suivi des personnes pendant deux mois, les tentatives volontaires "
          "d'induire des rêves lucides prédisaient une hausse de la dissociation (se sentir détaché de "
          "soi-même ou de ce qui nous entoure) et de la schizotypie (une tendance aux perceptions et aux "
          "croyances inhabituelles). La fréquence des rêves lucides, elle, n'était pas liée à des "
          "difficultés psychologiques {S17}. Ce sont des résultats encore préliminaires, pas un verdict, "
          "mais ils suffisent pour être prudent."],
         []),
        ("Qui ne devrait pas s'entraîner",
         ["Ne commencez pas l'entraînement au rêve lucide, ou arrêtez-le, si vous :"],
         ["avez vécu un épisode psychotique, ou des moments où il était difficile de savoir ce qui était "
          "réel (dissociation, déréalisation), ou êtes suivi pour l'un de ces troubles ;",
          "faites des cauchemars liés à un événement traumatique (cauchemars post-traumatiques) : ils "
          "méritent un professionnel, et la thérapie des cauchemars par le rêve lucide reste "
          "expérimentale {S19} ;",
          "souffrez d'insomnie en ce moment, ou suivez pour cela le parcours Sommeil d'Onira : les "
          "réveils nocturnes vont à l'encontre de ce que vous cherchez à reconstruire ;",
          "faites souvent des paralysies du sommeil qui vous effraient ;",
          "travaillez de nuit, ou devez conduire ou être pleinement alerte tôt le matin qui suit un "
          "réveil nocturne."]),
        ("La paralysie du sommeil, calmement",
         ["La paralysie du sommeil, c'est l'esprit qui se réveille alors que le corps est encore dans "
          "l'immobilité du sommeil où l'on rêve, parfois avec des images vives et effrayantes. Elle est "
          "liée au rêve lucide : les personnes qui rapportent davantage de l'un rapportent aussi "
          "davantage de l'autre {S21}. Elle passe d'elle-même, et se concentrer sur un petit mouvement, "
          "un doigt, un orteil, ou sur un son de la pièce peut aider à en sortir.",
          "Ce dernier conseil relève de la pratique courante, pas d'un essai. Si les épisodes sont "
          "fréquents ou vous font peur, parlez-en à un médecin."],
         []),
        ("Quand arrêter",
         ["Arrêtez, et parlez-en à un professionnel, si vos rêves deviennent difficiles à distinguer de "
          "la vie éveillée, si votre sommeil se dégrade ou si la pratique vous rend anxieux. Arrêter est "
          "simple : supprimez les réveils nocturnes, et gardez le journal du matin si vous l'aimez.",
          "Ces précautions s'appuient sur la recherche ; ce ne sont pas des critères médicaux. Dans le "
          "doute, demandez à votre médecin. Quant aux substances vendues pour provoquer des rêves "
          "lucides, elles relèvent de la médecine : parlez-en à un médecin ; Onira ne propose rien de "
          "tel."],
         []),
    ],
    "faq": [
        ("Le rêve lucide nuit-il au sommeil ?",
         "Les rêves lucides eux-mêmes ne sont pas connus pour nuire au sommeil. Les méthodes "
         "d'entraînement qui vous réveillent la nuit, elles, en coûtent {S16} : pas plus de deux ou "
         "trois nuits par semaine, et jamais avant une journée où vous devez conduire tôt ou être "
         "pleinement alerte."),
        ("Le rêve lucide peut-il provoquer des paralysies du sommeil ?",
         "Les deux sont liés : les personnes qui rapportent davantage de l'un rapportent aussi davantage "
         "de l'autre {S21}. Un lien ne prouve pas que l'un cause l'autre, mais si la paralysie du "
         "sommeil vous fait peur, c'est une bonne raison de ne pas vous entraîner."),
        ("Se souvenir de ses rêves est-il sans danger ?",
         "Oui. Aucun inconvénient n'a été trouvé au fait de prêter attention à ses rêves et de les "
         "noter. Les précautions de cette page concernent l'entraînement au rêve lucide."),
        ("Le rêve lucide peut-il aider contre les cauchemars ?",
         "C'est à l'étude, mais les preuves sont rares et contradictoires {S19}. Des cauchemars à "
         "répétition, surtout après un événement traumatique, méritent un médecin ou un spécialiste du "
         "sommeil."),
        ("Et les compléments pour faire des rêves lucides ?",
         "Les substances relèvent de la médecine. Parlez-en à un médecin ; Onira ne propose rien de tel."),
    ],
}


LANGS = [EN, FR, ES, PT, DE]
